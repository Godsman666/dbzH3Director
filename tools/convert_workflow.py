"""Convert a legacy Director workflow or API prompt into a new file, offline."""

import argparse
import json
from pathlib import Path


NAMES = {
    "MiniMaxH3Director" + suffix: "dbzH3Director" + suffix
    for suffix in (
        "", "Refine", "SelfLift", "SemanticBridge", "FaceRefine", "RelayVSR",
        "Conditioning", "PlannerConditioning", "GroupImageToVideo",
        "GroupReferenceToVideo", "GroupsCombine",
    )
}
NAMES["ComfyMiniMaxH3Director"] = "dbzH3Director"


def port(value):
    if value == "BDGROUP":
        return "DBZ_H3_GROUP_HEADER"
    if isinstance(value, str) and value.startswith("MMX_DIR_"):
        return "DBZ_H3_DIR_" + value[8:]
    return value


def migrate_node(node, key):
    old = node.get(key)
    if not isinstance(old, str) or old not in NAMES:
        return 0
    node[key] = NAMES[old]
    props = node.get("properties") or {}
    for obj, field in ((props, "Node name for S&R"), (node, "title"),
                       (node.get("_meta") or {}, "title")):
        title = obj.get(field)
        if isinstance(title, str):
            if title in NAMES:
                obj[field] = NAMES[title]
            elif title.startswith("MiniMax H3 Director"):
                obj[field] = title.replace("MiniMax H3 Director", "dbzH3Director", 1)
    if key == "type":
        for side in ("inputs", "outputs"):
            for socket in node.get(side) or []:
                if "type" in socket:
                    socket["type"] = port(socket["type"])
        widgets = node.get("widgets_values")
        if isinstance(widgets, dict) and "minimax_director_ui" in widgets:
            widgets["dbz_h3_director_ui"] = widgets.pop("minimax_director_ui")
    return 1


def migrate(graph):
    count = 0
    if isinstance(graph.get("nodes"), list):
        for node in graph["nodes"]:
            count += migrate_node(node, "type")
        for link in graph.get("links") or []:
            if isinstance(link, list) and len(link) > 5:
                link[5] = port(link[5])
            elif isinstance(link, dict) and "type" in link:
                link["type"] = port(link["type"])
        for sub in (graph.get("definitions") or {}).get("subgraphs", []):
            count += migrate(sub)
    else:
        for node in graph.values():
            if isinstance(node, dict):
                count += migrate_node(node, "class_type")
    for field in ("prompt", "workflow"):
        if isinstance(graph.get(field), dict):
            count += migrate(graph[field])
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    data = json.loads(args.source.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or not (converted := migrate(data)):
        parser.error("No legacy Director nodes found.")
    if args.destination.exists():
        parser.error("Choose a new destination. Existing files are never overwritten.")
    with args.destination.open("x", encoding="utf-8") as output:
        json.dump(data, output, ensure_ascii=False, indent=2)
    print(f"Converted {converted} node(s) to {args.destination}")
