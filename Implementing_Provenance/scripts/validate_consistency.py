import os
from rdflib import ConjunctiveGraph, URIRef

# Directories
DATA_DIR = "Named_Graph_RDF"

def validate_consistency():
    print("Validating multi-file consistency...")

    merged_graph = ConjunctiveGraph()

    # Load all RDF TTL files
    for file in os.listdir(DATA_DIR):
        if file.endswith(".ttl") and "schema" not in file and "provenance" not in file:
            file_path = os.path.join(DATA_DIR, file)
            print(f"Adding: {file_path}")
            merged_graph.parse(file_path, format="turtle")

    # -------------------------
    # 1️⃣ Check URI uniqueness
    # -------------------------
    uri_counts = {}
    for s in merged_graph.subjects():
        if isinstance(s, URIRef):
            uri_counts[s] = uri_counts.get(s, 0) + 1

    duplicates = [uri for uri, count in uri_counts.items() if count > 1]
    if duplicates:
        print("\n⚠️ Duplicate URIs found across files:")
        for uri in duplicates:
            print("  -", uri)
    else:
        print("\n✅ All URIs are unique across RDF files.")

    # -------------------------
    # 2️⃣ Check cross-file references (objects pointing to URIs)
    # -------------------------
    missing_refs = []
    all_subjects = set(merged_graph.subjects())
    for s, p, o in merged_graph:
        if isinstance(o, URIRef) and o not in all_subjects:
            missing_refs.append(f"Object URI {o} referenced but not defined as subject")

    if missing_refs:
        print("\n⚠️ Missing cross-file references found:")
        for msg in missing_refs:
            print("  -", msg)
    else:
        print("\n✅ All cross-file URI references exist.")

if __name__ == "__main__":
    validate_consistency()
