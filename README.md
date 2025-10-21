# Basic RDF-Powered Knowledge Graph

This repository is a **community learning resource** designed to teach step-by-step how to implement **RDF-based Knowledge Graphs** and extend them with **Provenance metadata** using **Named Graphs** and the **W3C PROV-O ontology**.

It contains two main parts:

1. `Basic_Implementation/` — Covers the fundamentals of RDF and ontology modeling.
2. `Implementing_Provenance/` — Builds on the basics to introduce provenance tracking and graph validation.

---

## Learning Objectives

By working through this repository, you will learn:

- How to model data using **RDF** and **Turtle syntax (`.ttl`)**
- How to create RDF triples programmatically from CSV data
- How to define ontologies using **schema.ttl**
- How to design **Named Graphs** for modular data separation
- How to represent **data provenance** using the **PROV-O ontology**
- How to validate and merge RDF graphs safely

---

## Repository Structure

```bash
Basic-RDF-Powered-Knowledge-Graph/
├── Basic_Implementation/
│   ├── ontology/                 # RDF schema definition
│   │   └── schema.ttl
│   ├── RDF/                      # Example RDF dataset
│   │   └── video_metadata.ttl
│   └── scripts/                  # Code for RDF generation
│       └── generate_rdf.py
│
├── Implementing_Provenance/
│   ├── config/                   # Namespace & graph configuration
│   │   ├── graph_sources.yml
│   │   └── namespaces.yml
│   ├── Named_Graph_RDF/          # Batch RDFs + Provenance graphs
│   │   ├── first_batch.ttl
│   │   ├── provenance.ttl
│   │   ├── schema.ttl
│   │   └── ...
│   ├── ontology/                 # Schema + PROV-O alignment
│   │   ├── provenance.ttl
│   │   └── schema.ttl
│   ├── Provenance_Datasets/      # Datasets with provenance metadata
│   │   ├── first_batch_metadata.csv
│   │   └── ...
│   └── scripts/                  # Core provenance scripts
│       ├── generate_rdf_with_provenance.py
│       ├── merge_named_graphs.py
│       ├── validate_consistency.py
│       ├── validate_provenance.py
│       └── validate_rdf.py
│
├── Data/                         # Raw & processed CSV datasets
│   ├── EDA_Datasets/
│   └── Provenance_Datasets/
│
├── Notebooks/                    # Jupyter notebooks for EDA & data prep
│   ├── 01_Video_Metadata_EDA.ipynb
│   └── 02_split_dataset_for_prov_demo.ipynb
│
├── pyproject.toml                # Project configuration (Python)
├── requirements.txt              # Python dependencies
├── LICENSE                       # License information
└── README.md                     # You're reading it!
````

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/Basic-RDF-Powered-Knowledge-Graph.git
cd Basic-RDF-Powered-Knowledge-Graph
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate RDF Data

Start with the basic RDF example:

```bash
python Basic_Implementation/scripts/generate_rdf.py
```

Then move to provenance-enhanced RDF generation:

```bash
python Implementing_Provenance/scripts/generate_rdf_with_provenance.py
```

### 4. Merge and Validate Named Graphs

```bash
python Implementing_Provenance/scripts/merge_named_graphs.py
python Implementing_Provenance/scripts/validate_provenance.py
```

---

## Concepts Illustrated

| Concept                                  | Description                                                                                                             |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **RDF (Resource Description Framework)** | A standard model for describing data relationships using triples (subject–predicate–object).                            |
| **Ontology (`schema.ttl`)**              | A formal vocabulary that defines classes, relationships, and constraints in your domain.                                |
| **Named Graphs**                         | Separate logical graphs that store related datasets or provenance data independently for traceability.                  |
| **Provenance (PROV-O)**                  | A W3C standard for representing origins and transformations of data — essential for accountability and reproducibility. |

---

## Example Workflow

1. **Start with raw CSV data**
   → Convert to RDF triples (`generate_rdf.py`)

2. **Enrich with provenance**
   → Add metadata like *who generated the data*, *when*, *from which source*

3. **Separate graphs by batch or process**
   → Store as Named Graphs (`Named_Graph_RDF/*.ttl`)

4. **Merge and validate**
   → Use consistency and provenance validation scripts

5. **Query in GraphDB or any SPARQL engine**
   → Ask provenance-aware questions like:

   ```sparql
   SELECT ?dataset ?agent
   WHERE {
       GRAPH ?g {
           ?dataset prov:wasAttributedTo ?agent .
       }
   }
   ```

---

## Educational Purpose

This repository is part of an educational initiative to help developers and researchers understand **how to build trustworthy, provenance-aware data systems** — a foundational step toward **Explainable and Accountable AI**.
