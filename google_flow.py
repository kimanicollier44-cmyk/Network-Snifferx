"""Google Flow seat - all 4 flows, plan-only.

FlowX, Workspace Studio, Flow Filmmaking, and DataX google_flow are
used to PLAN audit visuals (heatmaps, triangulation posters, report
films). Nothing is rendered and no live call is made: rendered=False,
live_calls=0 everywhere. Live rendering is HOLD gate
``live_video_generation``.
"""
from __future__ import annotations

FLOWS = [
    {"name": "FlowX", "job": "plan the audit workflow graph (13 subtasks)"},
    {"name": "Workspace Studio", "job": "plan the report workspace layout"},
    {"name": "Flow Filmmaking", "job": "plan a walkthrough film of a rogue-AP hunt"},
    {"name": "DataX google_flow", "job": "plan telemetry / heatmap data flow"},
]


def merged_plan() -> dict:
    return {"flows": FLOWS, "flow_names": [f["name"] for f in FLOWS],
            "all_flows_used": len(FLOWS) == 4,
            "total_live_calls": 0, "anything_rendered": False,
            "rendered": False, "live_calls": 0}
