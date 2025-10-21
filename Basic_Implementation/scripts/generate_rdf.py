from rdflib import Graph, Literal, Namespace, RDF
from rdflib.namespace import XSD
import pandas as pd

# Load dataset
Video_Metadata = pd.read_csv("../Data/EDA_Datasets/Video_Metadata.csv")


# Add Flow's Namespaces
EX = Namespace("http://flow.org/research#")

# Initialize RDF graph
g = Graph()

# Load ontology (schema.ttl)
g.parse("ontology/schema.ttl", format="turtle")

# Convert dataset rows to RDF triples
for idx, row in Video_Metadata.iterrows():
    video_uri = EX[f"Video_{idx+1}"]
    g.add((video_uri, RDF.type, EX.Video))

    # hasDuration
    if pd.notna(row.get("Approx Duration (ms)")):
        g.add((
            video_uri,
            EX.hasDuration,
            Literal(int(row["Approx Duration (ms)"]), datatype=XSD.integer)
        ))

    # hasDescription
    if pd.notna(row.get("Video Description (Original)")):
        g.add((
            video_uri,
            EX.hasDescription,
            Literal(row["Video Description (Original)"], datatype=XSD.string)
        ))

    # hasTitle
    if pd.notna(row.get("Video Title (Original)")):
        g.add((
            video_uri,
            EX.hasTitle,
            Literal(row["Video Title (Original)"], datatype=XSD.string)
        ))

    # hasPublishTimestamp
    if pd.notna(row.get("Video Publish Timestamp")):
        g.add((
            video_uri,
            EX.hasPublishTimestamp,
            Literal(row["Video Publish Timestamp"], datatype=XSD.dateTime)
        ))

# Serialize RDF graph to Turtle file
import os

output_path = "RDF/video_metadata.ttl"
# Ensure output directory exists
os.makedirs(os.path.dirname(output_path), exist_ok=True)

g.serialize(destination=output_path, format="turtle")

print(f"RDF KG successfully created and saved to {output_path}")
print(f"Total triples generated: {len(g)}")
