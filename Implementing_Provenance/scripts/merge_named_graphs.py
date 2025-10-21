import os
from rdflib import ConjunctiveGraph

INPUT_DIR = "Named_Graph_RDF"
OUTPUT_FILE = os.path.join(INPUT_DIR, "merged_graph.trig")

def merge_graphs():
    dataset = ConjunctiveGraph()

    # Load all RDF TTL files except ontology ones
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".ttl") and "schema" not in file and "provenance" not in file:
            file_path = os.path.join(INPUT_DIR, file)
            print(f"Adding: {file_path}")
            dataset.parse(file_path, format="turtle")

    dataset.serialize(destination=OUTPUT_FILE, format="trig")
    print(f"\nMerged all RDF graphs into: {OUTPUT_FILE}")

if __name__ == "__main__":
    merge_graphs()
