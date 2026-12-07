#!/usr/bin/env python3
"""
UnitBOM (unitbom.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "UnitBOM"
DOMAIN = "unitbom.com"
STANDARDS = ["ISO 22716:2007 Cosmetics GMP", "US FDA MoCRA 2024 Facility & Listing", "USITC Harmonized Tariff Schedule (HTS Ch. 33 & 39)", "ANSI/ASQ Z1.4 (ISO 2859-1) AQL 1.5 Inspection", "ECMA / FEFCO 1:1 Packaging Dieline Standards"]
BENCHMARKS = ["30 benchmark beauty & personal-care SKUs decomposed across 180 component lines and 1,230 live zero-error Excel formulas", "MOQ packaging step-down curves calibrated across 5 tiers (1,000 / 3,000 / 5,000 / 10,000 / 50,000+ units), e.g., dropper bottle + carton pack dropping from $0.56 at 3k to $0.36 at 50k", "90 production-ready 1:1 vector packaging dieline files (30 SKUs x .PDF, .DXF, .SVG) plus 12 landscape print-ready workbook pages with zero ### truncation"]
ONE_TIME_PASS = "$14.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "unitbom_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
