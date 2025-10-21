import os
from rdflib import Graph, ConjunctiveGraph, Namespace, URIRef
from rdflib.namespace import RDF, XSD, RDFS

# Directories
DATA_DIR = "Named_Graph_RDF"

# Namespaces
EX = Namespace("http://flow.org/research#")
PROV = Namespace("http://www.w3.org/ns/prov#")

def validate_provenance():
    print("Validating named graphs and provenance metadata...")

    merged_graph = ConjunctiveGraph()

    # Load all RDF TTL files
    for file in os.listdir(DATA_DIR):
        if file.endswith(".ttl") and "schema" not in file and "provenance" not in file:
            file_path = os.path.join(DATA_DIR, file)
            print(f"Adding graph: {file_path}")
            merged_graph.parse(file_path, format="turtle")

    # Track errors
    missing_prov_triples = []

    # Iterate over all named graphs
    for graph_uri in set(merged_graph.contexts()):
        g = merged_graph.get_context(graph_uri.identifier)
        print(f"\nChecking graph: {graph_uri.identifier}")

        # -------------------------
        # 1️⃣ Named graph existence validation
        # -------------------------
        if g.identifier is None:
            print("⚠️  Graph has no identifier!")

        # -------------------------
        # 2️⃣ Provenance validation
        # -------------------------
        # Required PROV triples
        entities = list(g.subjects(RDF.type, PROV.Entity))
        activities = list(g.subjects(RDF.type, PROV.Activity))

        if not entities:
            missing_prov_triples.append(f"{graph_uri.identifier}: Missing PROV Entity")
        if not activities:
            missing_prov_triples.append(f"{graph_uri.identifier}: Missing PROV Activity")

        for entity in entities:
            # wasGeneratedBy
            if not list(g.objects(entity, PROV.wasGeneratedBy)):
                missing_prov_triples.append(f"{graph_uri.identifier}: {entity} missing prov:wasGeneratedBy")
            # generatedAtTime
            if not list(g.objects(entity, PROV.generatedAtTime)):
                missing_prov_triples.append(f"{graph_uri.identifier}: {entity} missing prov:generatedAtTime")
            # wasAttributedTo
            if not list(g.objects(entity, PROV.wasAttributedTo)):
                missing_prov_triples.append(f"{graph_uri.identifier}: {entity} missing prov:wasAttributedTo")

    # -------------------------
    # Summary
    # -------------------------
    if missing_prov_triples:
        print("\n⚠️  Provenance validation issues found:")
        for msg in missing_prov_triples:
            print("  -", msg)
    else:
        print("\n✅ All named graphs have required provenance metadata.")

if __name__ == "__main__":
    validate_provenance()
