#!/usr/bin/env python3
"""
Identity Fabric Ontology V2 - Graph Validation Script
Validates the JSON graph against all structural and semantic rules.
"""

import json
from collections import Counter

def validate_graph(nodes, edges):
    """
    Validate the graph structure and semantics.
    Returns: (success: bool, errors: list, stats: dict)
    """
    errors = []
    node_ids = {n["id"] for n in nodes}

    # 1. No dangling edges
    for e in edges:
        if e["source"] not in node_ids:
            errors.append(f"Dangling source: {e['source']}")
        if e["target"] not in node_ids:
            errors.append(f"Dangling target: {e['target']}")

    # 2. No orphan nodes
    connected = set()
    for e in edges:
        connected.add(e["source"])
        connected.add(e["target"])
    orphans = node_ids - connected
    if len(orphans) > 0:
        errors.append(f"Orphan nodes: {orphans}")

    # 3. No duplicate node IDs
    if len(node_ids) != len(nodes):
        errors.append("Duplicate node IDs detected")

    # 4. No duplicate edges
    edge_triples = [(e["source"], e["target"], e["relationship_type"]) for e in edges]
    if len(set(edge_triples)) != len(edge_triples):
        duplicates = [t for t in edge_triples if edge_triples.count(t) > 1]
        errors.append(f"Duplicate edges: {set(duplicates)}")

    # 5. Vocabulary check
    VOCAB = {
        "structured_by", "implements", "anchored_by", "transitions_to",
        "enables", "governs", "enforces", "composes_into", "monitors",
        "inherits_from", "projects_as", "tears", "mitigated_by",
        "cascades_to", "degrades", "emerges_from", "propagates_through"
    }
    for e in edges:
        if e["relationship_type"] not in VOCAB:
            errors.append(f"Unknown relationship type: {e['relationship_type']}")

    # 6. Minimum usage (each type must be used >= 2 times)
    type_counts = Counter(e["relationship_type"] for e in edges)
    for t, c in type_counts.items():
        if c < 2:
            errors.append(f"Singleton type: {t} used only {c} time(s)")

    # 7. Layer validation
    for n in nodes:
        if n["layer"] not in {0, 1, 2, 3, 4, 5}:
            errors.append(f"Invalid layer: {n['layer']} for node {n['id']}")

    # 8. Expected layer distribution
    layer_counts = Counter(n["layer"] for n in nodes)
    expected = {0: 16, 1: 14, 2: 20, 3: 27, 4: 18, 5: 8}
    for layer, count in expected.items():
        if layer_counts.get(layer, 0) != count:
            errors.append(f"Layer {layer}: expected {count} nodes, got {layer_counts.get(layer, 0)}")

    # 9. Semantic integrity - emerges_from (L5 -> L3)
    for e in edges:
        if e["relationship_type"] == "emerges_from":
            source_layer = next((n["layer"] for n in nodes if n["id"] == e["source"]), None)
            target_layer = next((n["layer"] for n in nodes if n["id"] == e["target"]), None)
            if source_layer != 5:
                errors.append(f"emerges_from source must be Layer 5: {e['source']} is Layer {source_layer}")
            if target_layer != 3:
                errors.append(f"emerges_from target must be Layer 3: {e['target']} is Layer {target_layer}")

    # 10. Semantic integrity - degrades (L4 -> L5)
    for e in edges:
        if e["relationship_type"] == "degrades":
            source_layer = next((n["layer"] for n in nodes if n["id"] == e["source"]), None)
            target_layer = next((n["layer"] for n in nodes if n["id"] == e["target"]), None)
            if source_layer != 4:
                errors.append(f"degrades source must be Layer 4: {e['source']} is Layer {source_layer}")
            if target_layer != 5:
                errors.append(f"degrades target must be Layer 5: {e['target']} is Layer {target_layer}")

    # Stats
    stats = {
        "node_count": len(nodes),
        "edge_count": len(edges),
        "relationship_types": len(type_counts),
        "layer_distribution": dict(layer_counts),
        "type_usage": dict(type_counts)
    }

    return len(errors) == 0, errors, stats


def main():
    """Load and validate the graph JSON."""
    print("=" * 80)
    print("Identity Fabric Ontology V2 - Graph Validation")
    print("=" * 80)

    # Load the graph
    with open("identity_fabric_v2_graph.json", "r") as f:
        graph = json.load(f)

    nodes = graph["nodes"]
    edges = graph["edges"]

    print(f"\nLoaded graph: {len(nodes)} nodes, {len(edges)} edges")

    # Validate
    success, errors, stats = validate_graph(nodes, edges)

    # Report
    print("\n" + "=" * 80)
    print("VALIDATION RESULTS")
    print("=" * 80)

    if success:
        print("\n✅ VALIDATION PASSED!")
        print(f"\n{stats['node_count']} nodes, {stats['edge_count']} edges, {stats['relationship_types']} relationship types")
        print("\nLayer distribution:")
        for layer in sorted(stats['layer_distribution'].keys()):
            print(f"  Layer {layer}: {stats['layer_distribution'][layer]} nodes")
        print("\nRelationship type usage:")
        for rel_type in sorted(stats['type_usage'].keys()):
            print(f"  {rel_type}: {stats['type_usage'][rel_type]}")
    else:
        print("\n❌ VALIDATION FAILED!")
        print(f"\nFound {len(errors)} error(s):")
        for i, err in enumerate(errors, 1):
            print(f"  {i}. {err}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
