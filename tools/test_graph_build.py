#!/usr/bin/env python3
"""Tests for graph_build: fa/en search pairs and pack check. Stdlib only."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import graph_build as g

PAIRS = [
    ("بریدگی برچسب پنل", "LAW-PANELGEN-06"),
    ("panel label truncation", "LAW-PANELGEN-06"),
    ("صفحه کامل نه پاپ‌آپ", "LAW-PANELGEN-03"),
    ("full page not popup", "LAW-PANELGEN-03"),
    ("منوی کناری موبایل", "LAW-PANELGEN-08"),
    ("mobile sidebar", "LAW-PANELGEN-08"),
    ("بدون رفرش و پرش اسکرول", "LAW-PANELGEN-04"),
    ("no refresh scroll jump", "LAW-PANELGEN-04"),
    ("استاندارد فایل و پکیج", "LAW-FILEPKG-01"),
    ("file and package standard", "LAW-FILEPKG-01"),
    ("کد تکراری ممنوع", "LAW-FILEPKG-02"),
    ("no duplicate code", "LAW-FILEPKG-02"),
    ("بررسی امنیتی دیتابیس", "LAW-DBSEC-01"),
    ("database security review", "LAW-DBSEC-01"),
    ("تزریق SQL و جدایی مستاجر", "LAW-DBSEC-02"),
    ("SQL injection tenant isolation", "LAW-DBSEC-02"),
    ("هکر دفاعی همیشه حاضر", "LAW-SEC-01"),
    ("always-on defensive hacker", "LAW-SEC-01"),
    ("امنیت اتصال خارجی", "LAW-EXTCONN-01"),
    ("external connection security", "LAW-EXTCONN-01"),
    ("وب‌هوک و SSRF", "LAW-EXTCONN-02"),
    ("webhook SSRF", "LAW-EXTCONN-02"),
    ("قوانین انگلیسی گزارش فارسی", "LAW-GEN-15"),
    ("laws english report user language", "LAW-GEN-15"),
    ("نشست پنل CSRF XSS", "LAW-PANELGEN-25"),
    ("panel session CSRF XSS", "LAW-PANELGEN-25"),
]


def main():
    graph = g.build(g.ROOT / "templates" / "project-laws", g.ROOT / "skills")
    failed = 0
    for query, expected in PAIRS:
        results = g.search(graph, query)
        top = results[0][1]["id"] if results else "NONE"
        ok = top == expected
        failed += 0 if ok else 1
        print(f"{'OK ' if ok else 'FAIL'} {query} -> {top} (expected {expected})")
    errors = g.check()
    print(f"check errors: {len(errors)}")
    for e in errors:
        print("ERROR", e)
    print(graph["counts"])
    return 1 if failed or errors else 0


if __name__ == "__main__":
    sys.exit(main())
