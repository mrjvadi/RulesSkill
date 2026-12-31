#!/usr/bin/env python3
"""Generic graph builder: laws registry + skills -> GRAPH.json + GRAPH.md.

Usage: python3 tools/graph_build.py --project templates/project-laws
Stdlib only, local only, no network.
"""
import argparse, json, re
from pathlib import Path

LAW_RE = re.compile(r"LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{2}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="templates/project-laws")
    ap.add_argument("--skills", default="skills")
    args = ap.parse_args()
    project = Path(args.project)
    nodes, edges = [], []
    seen = set()
    def add(node_id, kind, title):
        if node_id not in seen:
            seen.add(node_id)
            nodes.append({"id": node_id, "kind": kind, "title": title})
    for md in sorted(project.glob("LAWS*.md")):
        for law in sorted(set(LAW_RE.findall(md.read_text(encoding="utf-8")))):
            if "<" in law:
                continue
            add(law, "law", law)
            edges.append({"from": law, "to": "registry", "kind": "registered_in"})
    add("registry", "registry", str(project))
    skills = Path(args.skills)
    if skills.exists():
        for skill in sorted(skills.glob("*/SKILL.md")):
            name = skill.parent.name
            add(name, "skill", name)
            edges.append({"from": name, "to": "registry", "kind": "reads"})
    graph = {"nodes": nodes, "edges": edges,
             "counts": {"nodes": len(nodes), "edges": len(edges),
                        "laws": sum(1 for n in nodes if n["kind"] == "law"),
                        "skills": sum(1 for n in nodes if n["kind"] == "skill")}}
    (project / "GRAPH.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# گراف پروژه", "",
             f"- گره: {graph['counts']['nodes']}",
             f"- قانون: {graph['counts']['laws']}",
             f"- اسکیل: {graph['counts']['skills']}",
             f"- یال: {graph['counts']['edges']}", "", "## گره‌ها"]
    lines += [f"- `{n['id']}` ({n['kind']})" for n in nodes]
    (project / "GRAPH.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(graph["counts"])

if __name__ == "__main__":
    main()
