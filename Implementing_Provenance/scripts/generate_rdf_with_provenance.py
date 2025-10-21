import os
import yaml
import pandas as pd
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD
from datetime import datetime
import hashlib

# Load Configurations
CONFIG_DIR = "config"
DATA_DIR = "Provenance_Datasets"
OUTPUT_DIR = "Named_Graph_RDF"
ONTOLOGY_DIR = "ontology"

# Load namespaces
with open(os.path.join(CONFIG_DIR, "namespaces.yml")) as f:
    ns_config = yaml.safe_load(f)["namespaces"]

# Load graph sources
with open(os.path.join(CONFIG_DIR, "graph_sources.yml")) as f:
    graph_config = yaml.safe_load(f)["graphs"]

# Define Namespaces
EX = Namespace(ns_config["ex"])
PROV = Namespace(ns_config["prov"])

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load Ontologies
schema_graph = Graph()
schema_graph.parse(os.path.join(ONTOLOGY_DIR, "schema.ttl"), format="ttl")

prov_graph = Graph()
prov_graph.parse(os.path.join(ONTOLOGY_DIR, "provenance.ttl"), format="ttl")

# Function to generate RDF for each batch
def process_csv_to_rdf(batch_name: str, csv_path: str, graph_uri: str):
    print(f"Processing {batch_name} -> {csv_path}")

    df = pd.read_csv(csv_path)
    g = Graph(identifier=URIRef(graph_uri))  # Named graph

    # Bind namespaces
    g.bind("ex", EX)
    g.bind("prov", PROV)
    g.bind("xsd", XSD)
    g.bind("rdf", RDF)
    g.bind("rdfs", RDFS)

    # Iterate over rows
    for i, row in df.iterrows():
        # -----------------------------
        # Option D: Hash-based unique URI
        # -----------------------------
        hash_input = f"{batch_name}-{row.get('Video Title (Original)', '')}-{row.get('Video Publish Timestamp', '')}"
        uid = hashlib.md5(hash_input.encode()).hexdigest()
        video_uri = URIRef(f"{EX}video_{uid}")

        g.add((video_uri, RDF.type, EX.Video))

        # Add properties if not missing
        if pd.notna(row.get("Video Title (Original)")):
            g.add((video_uri, EX.hasTitle, Literal(row["Video Title (Original)"], datatype=XSD.string)))
        if pd.notna(row.get("Video Description (Original)")):
            g.add((video_uri, EX.hasDescription, Literal(row["Video Description (Original)"], datatype=XSD.string)))
        if pd.notna(row.get("Approx Duration (ms)")):
            g.add((video_uri, EX.hasDuration, Literal(int(row["Approx Duration (ms)"]), datatype=XSD.integer)))
        if pd.notna(row.get("Video Publish Timestamp")):
            g.add((video_uri, EX.publishTimestamp, Literal(row["Video Publish Timestamp"], datatype=XSD.dateTime)))

    # Add Provenance Metadata
    batch_entity = URIRef(f"{graph_uri}#entity")
    generation_activity = URIRef(f"{graph_uri}#activity")

    g.add((batch_entity, RDF.type, PROV.Entity))
    g.add((generation_activity, RDF.type, PROV.Activity))
    g.add((batch_entity, PROV.wasGeneratedBy, generation_activity))
    g.add((batch_entity, PROV.generatedAtTime, Literal(datetime.utcnow().isoformat(), datatype=XSD.dateTime)))
    g.add((batch_entity, PROV.wasAttributedTo, URIRef(f"{EX}FlowRDFGenerator")))

    # Serialize
    output_file = os.path.join(OUTPUT_DIR, f"{batch_name}.ttl")
    g.serialize(destination=output_file, format="turtle")
    print(f"Saved RDF graph: {output_file}")

# Process All CSVs
for batch_name, graph_uri in graph_config.items():
    csv_path = os.path.join(DATA_DIR, f"{batch_name}_metadata.csv")
    if os.path.exists(csv_path):
        process_csv_to_rdf(batch_name, csv_path, graph_uri)
    else:
        print(f"Missing: {csv_path}")

# Save Ontologies as Reference
schema_graph.serialize(os.path.join(OUTPUT_DIR, "schema.ttl"), format="turtle")
prov_graph.serialize(os.path.join(OUTPUT_DIR, "provenance.ttl"), format="turtle")
print("\nAll batches processed successfully.")
