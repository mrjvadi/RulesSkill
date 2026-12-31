#!/usr/bin/env python3
"""Graph builder + fa/en search + pack check.

Usage:
  python3 tools/graph_build.py --project templates/project-laws
  python3 tools/graph_build.py --project templates/project-laws --search "panel label truncation"
  python3 tools/graph_build.py --check
Stdlib only, local only, no network. Builds GRAPH.json + GRAPH.md in the
project folder from pack laws (laws/), the project registry and skills.
Law nodes carry fa/en titles and keywords from their heading and the
keywords line; skill nodes carry their description.
"""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAW_HEADING = re.compile(r"^#{2,3}\s+(LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{2})\s+—\s+(.+)$", re.M)
KEYWORDS = re.compile(r"^-\s+(?:Keywords|کلیدواژه):\s*(.+)$", re.M)


def rel(path):
    path = Path(path)
    if path.is_relative_to(ROOT):
        return str(path.relative_to(ROOT))
    return path.name


def parse_laws(path):
    raw = Path(path).read_text(encoding="utf-8")
    # Headings inside code fences are examples, never laws.
    text = re.sub(r"```.*?```", "", raw, flags=re.S)
    out = []
    heads = list(LAW_HEADING.finditer(text))
    for i, m in enumerate(heads):
        body = text[m.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        title = m.group(2).strip()
        fa, _, en = title.partition(" — ")
        kw = KEYWORDS.search(body)
        st = re.search(r"^-\s+(?:Status|وضعیت):\s*(\w+)", body, re.M)
        out.append({"id": m.group(1), "kind": "law", "title": title,
                    "title_fa": fa.strip(), "title_en": en.strip(),
                    "keywords": kw.group(1).strip() if kw else "",
                    "status": st.group(1).lower() if st else "approved",
                    "source": rel(path)})
    return out


def parse_skill(path):
    text = Path(path).read_text(encoding="utf-8")
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    desc = m.group(1).strip() if m else ""
    return {"id": Path(path).parent.name, "kind": "skill",
            "title": Path(path).parent.name, "title_fa": desc, "title_en": "",
            "keywords": desc, "source": rel(path)}


def build(project, skills_dir):
    nodes, edges, seen = [], [], {}
    def add(node):
        if node["id"] in seen and node["kind"] == "law":
            raise SystemExit(f"duplicate law id in graph: {node['id']}")
        if node["id"] not in seen:
            seen[node["id"]] = node
            nodes.append(node)
        return seen[node["id"]]
    add({"id": "registry", "kind": "registry", "title": "registry",
         "title_fa": "رجیستری قوانین", "title_en": "law registry",
         "keywords": "", "source": rel(project)})
    law_files = sorted((ROOT / "laws").glob("*.md")) + sorted(Path(project).glob("LAWS*.md"))
    for md in law_files:
        for law in parse_laws(md):
            add(law)
            edges.append({"from": law["id"], "to": "registry", "kind": "registered_in"})
            if law["id"].startswith("LAW-PANELGEN-"):
                edges.append({"from": law["id"], "to": "pack-panel-uiux", "kind": "executed_by"})
            if law["id"].startswith("LAW-FILEPKG-"):
                edges.append({"from": law["id"], "to": "pack-rules", "kind": "executed_by"})
            if law["id"].startswith("LAW-DBSEC-"):
                edges.append({"from": law["id"], "to": "pack-database-security", "kind": "executed_by"})
            if law["id"].startswith(("LAW-SEC-", "LAW-EXTCONN-")):
                edges.append({"from": law["id"], "to": "pack-specialists", "kind": "executed_by"})
    skills = Path(skills_dir)
    if skills.exists():
        for skill in sorted(skills.glob("*/SKILL.md")):
            node = add(parse_skill(skill))
            edges.append({"from": node["id"], "to": "registry", "kind": "reads"})
    nodes.sort(key=lambda n: (n["kind"], n["id"]))
    edges = [{"from": a, "to": b, "kind": c}
             for a, b, c in sorted({(e["from"], e["to"], e["kind"]) for e in edges})]
    counts = {"nodes": len(nodes), "edges": len(edges),
              "laws": sum(1 for n in nodes if n["kind"] == "law"),
              "skills": sum(1 for n in nodes if n["kind"] == "skill")}
    return {"nodes": nodes, "edges": edges, "counts": counts}


def norm(s):
    return re.sub(r"\s+", " ", s.lower().replace("‌", " ").replace("-", " ")).strip()


def search(graph, query, limit=5):
    q = norm(query)
    tokens = [t for t in q.split() if len(t) > 1]
    scored = []
    for n in graph["nodes"]:
        if n.get("status") == "superseded":
            continue
        hay_title = norm(n["title_fa"] + " " + n["title_en"] + " " + n["id"])
        hay_kw = norm(n["keywords"])
        score = 0
        if q and q in hay_title:
            score += 100
        if q and q in hay_kw:
            score += 80
        for t in tokens:
            if t in hay_title:
                score += 10
            if t in hay_kw:
                score += 6
        if score:
            scored.append((score, n["id"], n))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [(s, n) for s, _, n in scored[:limit]]


def check():
    errors = []
    ids = {}
    for md in sorted((ROOT / "laws").glob("*.md")):
        for law in parse_laws(md):
            if law["id"] in ids:
                errors.append(f"duplicate law id {law['id']}")
            ids[law["id"]] = str(md)
            if law["id"] not in {f"LAW-GEN-{i:02d}" for i in range(1, 15)} and not law["keywords"]:
                errors.append(f"law without keywords: {law['id']}")
    for md in sorted((ROOT / "laws").glob("*.md")):
        raw = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for line in raw.splitlines():
            if re.match(r"^#{2,3}\s+LAW-", line) and not LAW_HEADING.match(line):
                errors.append(f"malformed law heading in {md.name}: {line}")
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        yaml_path = skill_md.parent / "skill.yaml"
        if not yaml_path.exists():
            errors.append(f"missing skill.yaml: {name}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        ytext = yaml_path.read_text(encoding="utf-8")
        fm = re.search(r"^name:\s*(\S+)", text, re.M)
        ym = re.search(r'^name:\s*"?([^"\n]+)"?', ytext, re.M)
        if not fm or not ym or fm.group(1) != ym.group(1).strip():
            errors.append(f"name mismatch frontmatter/skill.yaml: {name}")
        if fm and fm.group(1) != name.replace("-", "_"):
            errors.append(f"skill name does not match folder: {name}")
        for ref in re.findall(r"`(\.\./[^`]+)`", text):
            if not (skill_md.parent / ref).resolve().exists():
                errors.append(f"broken reference in {name}: {ref}")
    for md in [ROOT / "README.md"] + sorted((ROOT / "laws").glob("*.md")):
        for ref in re.findall(r"`((?:laws|skills|templates|tools)/[^`]+)`",
                              md.read_text(encoding="utf-8")):
            if "<" not in ref and not (ROOT / ref.rstrip("/")).exists():
                errors.append(f"broken reference in {md.name}: {ref}")
    return errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="templates/project-laws")
    ap.add_argument("--skills", default=str(ROOT / "skills"))
    ap.add_argument("--search", default=None)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        errors = check()
        for e in errors:
            print("ERROR", e)
        print(f"check errors: {len(errors)}")
        return 1 if errors else 0
    project = Path(args.project)
    if not project.is_absolute():
        project = Path.cwd() / project
    graph = build(project, args.skills)
    if args.search:
        print(graph["counts"])
        for score, node in search(graph, args.search):
            print(f"{score}\t{node['id']}\t{node['title']}")
        return 0
    for name in ("GRAPH.json", "GRAPH.md"):
        if (project / name).is_symlink():
            print(f"ERROR refusing to write through symlink: {project / name}")
            return 1
    (project / "GRAPH.json").write_text(
        json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# گراف پروژه", "",
             f"- گره: {graph['counts']['nodes']}",
             f"- قانون: {graph['counts']['laws']}",
             f"- اسکیل: {graph['counts']['skills']}",
             f"- یال: {graph['counts']['edges']}", "", "## گره‌ها"]
    lines += [f"- `{n['id']}` ({n['kind']}) — {n['title']}" for n in graph["nodes"]]
    (project / "GRAPH.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(graph["counts"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
