import os
from rdflib import Graph, URIRef, Literal, Namespace
from rdflib.namespace import RDF, XSD, RDFS

# Directories
DATA_DIR = "Named_Graph_RDF"
ONTOLOGY_DIR = "ontology"

# Namespace
EX = Namespace("http://flow.org/research#")

def validate_rdf():
    print("Validating RDF graphs...")

    # Load ontology/schema
    schema = Graph()
    schema_path = os.path.join(ONTOLOGY_DIR, "schema.ttl")
    schema.parse(schema_path, format="turtle")
    print(f"Loaded ontology from {schema_path}")

    # Extract valid predicates, their domains and ranges
    valid_predicates = set()
    predicate_domains = dict()
    predicate_ranges = dict()

    for s, p, o in schema:
        # Identify all predicates
        if p == RDF.type and o == RDF.Property:
            valid_predicates.add(s)

        # Capture domain
        if p == RDFS.domain:
            predicate_domains[s] = o

        # Capture range
        if p == RDFS.range:
            predicate_ranges[s] = o

    print("Loaded predicates with domain and range:")
    for pred in valid_predicates:
        domain = predicate_domains.get(pred, "None")
        range_ = predicate_ranges.get(pred, "None")
        print(f"  - {pred} | domain: {domain}, range: {range_}")

    # Track unknown predicates
    unknown_predicates = set()

    # Validate RDF files
    for file in os.listdir(DATA_DIR):
        if file.endswith(".ttl") and "schema" not in file and "provenance" not in file:
            g = Graph()
            g.parse(os.path.join(DATA_DIR, file), format="turtle")

            print(f"\nChecking {file}:")
            for s, p, o in g:
                # Predicate existence validation
                if p not in valid_predicates and not str(p).startswith("http://www.w3.org/"):
                    print(f"Unknown predicate: {p}")
                    unknown_predicates.add(p)

                # Domain validation
                if p in predicate_domains:
                    expected_domain = predicate_domains[p]
                    # Get type(s) of subject
                    subject_types = set(o2 for s2, p2, o2 in g.triples((s, RDF.type, None)))
                    if expected_domain not in subject_types:
                        print(f"Domain violation: {s} using {p} but subject type(s) {subject_types} != {expected_domain}")

                # Range validation
                if p in predicate_ranges:
                    expected_range = predicate_ranges[p]
                    if isinstance(o, Literal):
                        if expected_range == XSD.string and not isinstance(o.value, str):
                            print(f"Range violation: {o} for {p} expected xsd:string")
                        elif expected_range == XSD.integer and not isinstance(o.value, int):
                            print(f"Range violation: {o} for {p} expected xsd:integer")
                        elif expected_range == XSD.dateTime and not isinstance(o.value, str):
                            # rdflib converts dateTime to string, so we might need further parsing to validate
                            pass
                    elif isinstance(o, URIRef):
                        # For object URIs, you could add type checks if ontology defines object classes
                        pass

                # Optional: check for empty literals
                if isinstance(o, str) and len(o.strip()) == 0:
                    print(f"Empty literal for subject {s}")

    # Summary
    if unknown_predicates:
        print("\nSummary of unknown predicates found:")
        for p in sorted(unknown_predicates):
            print("  -", p)
    else:
        print("\nAll predicates are defined in the ontology.")

    print("\nValidation complete.")

if __name__ == "__main__":
    validate_rdf()
