#!/usr/bin/env python3
"""
UnitBOM Studio (unitbom.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.unitbom"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "estimate_open_book_cosmetic_fob",
        "description": "Compute open-book Tier-1 OEM FOB unit cost breakdown across 6 sub-components for flagship beauty/personal-care archetypes across 1,000 to 100,000 MOQ tiers.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "archetype": {"type": "string", "enum": ["hydrocolloid_acne_patch_36ct", "airless_serum_30ml", "hydrogel_mask_pair", "single_serve_mouthwash_pod_20ct"]},
                "order_qty_units": {"type": "integer", "default": 10000},
                "custom_mold_nre_usd": {"type": "number", "default": 0.0}
            },
            "required": ["archetype"]
        }
    },
    {
        "name": "calculate_cpg_retail_keystone_waterfall",
        "description": "Calculate landed unit COGS (FOB + freight + HTS duty) and net contribution margin across DTC Shopify, Amazon FBA, and brick-and-mortar retail + distributor keystone stacks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "fob_unit_usd": {"type": "number"},
                "msrp_retail_usd": {"type": "number"},
                "freight_and_duty_pct": {"type": "number", "default": 18.0},
                "retailer_margin_pct": {"type": "number", "default": 55.0},
                "distributor_margin_pct": {"type": "number", "default": 15.0}
            },
            "required": ["fob_unit_usd", "msrp_retail_usd"]
        }
    },
    {
        "name": "get_unitbom_pricing_and_endpoints",
        "description": "Return verified December 2026 UnitBOM Studio one-time workbook tiers, unpacked deliverables, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

BASE_10K = {
    "hydrocolloid_acne_patch_36ct": {"formula_or_matrix": 0.148, "primary_liner_or_bottle": 0.032, "secondary_pouch": 0.048, "retail_carton": 0.072, "cleanroom_conversion": 0.062, "oem_margin_13pct": 0.048},
    "airless_serum_30ml": {"formula_or_matrix": 0.340, "primary_liner_or_bottle": 0.490, "secondary_pouch": 0.000, "retail_carton": 0.145, "cleanroom_conversion": 0.165, "oem_margin_13pct": 0.150},
    "hydrogel_mask_pair": {"formula_or_matrix": 0.135, "primary_liner_or_bottle": 0.038, "secondary_pouch": 0.052, "retail_carton": 0.065, "cleanroom_conversion": 0.058, "oem_margin_13pct": 0.045},
    "single_serve_mouthwash_pod_20ct": {"formula_or_matrix": 0.240, "primary_liner_or_bottle": 0.380, "secondary_pouch": 0.110, "retail_carton": 0.135, "cleanroom_conversion": 0.145, "oem_margin_13pct": 0.130},
}

def handle_tool(name, args):
    if name == "estimate_open_book_cosmetic_fob":
        arch = args["archetype"]
        qty = max(500, int(args.get("order_qty_units", 10000)))
        nre = float(args.get("custom_mold_nre_usd", 0.0))
        mult = 1.42 if qty < 3000 else (1.22 if qty < 5000 else (1.10 if qty < 10000 else (0.89 if qty >= 50000 else 1.0)))
        b = BASE_10K[arch]
        lines = {k: round(v * (mult if k != "formula_or_matrix" else (1.08 if qty < 3000 else 1.0)), 4) for k, v in b.items()}
        recurring_fob = round(sum(lines.values()), 3)
        nre_per_unit = round(nre / qty, 4)
        return {
            "archetype": arch,
            "order_qty_units": qty,
            "sub_components_usd": lines,
            "recurring_unit_fob_usd": recurring_fob,
            "isolated_nre_mold_per_unit_usd": nre_per_unit,
            "po1_total_unit_usd": round(recurring_fob + nre_per_unit, 3),
            "interactive_30sku_studio": "https://unitbom.com/?utm_source=mcp_server"
        }
    if name == "calculate_cpg_retail_keystone_waterfall":
        fob = float(args["fob_unit_usd"])
        msrp = float(args["msrp_retail_usd"])
        landed = round(fob * (1.0 + float(args.get("freight_and_duty_pct", 18.0)) / 100.0), 3)
        ret_keep = msrp * (1.0 - float(args.get("retailer_margin_pct", 55.0)) / 100.0)
        brand_wholesale_net = round(ret_keep * (1.0 - float(args.get("distributor_margin_pct", 15.0)) / 100.0), 3)
        return {
            "landed_unit_cogs_usd": landed,
            "dtc_gross_margin_pct": round((msrp - landed) / msrp * 100.0, 2),
            "retail_via_distributor_net_revenue_usd": brand_wholesale_net,
            "retail_via_distributor_gross_margin_pct": round((brand_wholesale_net - landed) / max(0.01, brand_wholesale_net) * 100.0, 2),
            "studio_url": "https://unitbom.com/"
        }
    if name == "get_unitbom_pricing_and_endpoints":
        return {
            "studio": "https://unitbom.com/",
            "pricing_manifest": "https://unitbom.com/pricing.md",
            "decision_matrix": "https://unitbom.com/alternatives/diy-cosmetic-cogs-spreadsheets-and-mrp-vs-unitbom-open-book-fob.md",
            "one_time_tiers_usd": {"free_7sheet_sample": 0.0, "starter_6sku": 4.90, "master_30sku_1230_formulas": 14.90, "vip_all_in_vault": 29.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
