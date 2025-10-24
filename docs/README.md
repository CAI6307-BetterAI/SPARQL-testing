# RDF/SPARQL vs FAISS Pipeline Exploration

This project compares two fundamental approaches for data querying and retrieval:

1. **RDF/SPARQL**: Semantic web technology for structured, relationship-based querying
2. **FAISS**: Facebook's library for efficient vector similarity search

## 🚀 Quick Start

### Option 1: Basic Demo (No Dependencies)
```bash
python rdf-demo.py
```
This runs a mock implementation showing the concepts without requiring any external libraries.

### Option 2: Full Implementation
```bash
# Install dependencies
pip install -r requirements.txt

# Run full comparison
python rdf-exploring.py
```

### Option 3: Windows PowerShell Setup
```powershell
# Run as Administrator for best results
.\install-packages.ps1
python rdf-exploring.py
```

## 📁 Files Overview

- **`rdf-exploring.py`** - Full implementation with real RDF and FAISS
- **`rdf-demo.py`** - Basic demo with mock implementations  
- **`requirements.txt`** - Python dependencies
- **`install-packages.ps1`** - Windows installation script

## 🔍 What This Explores

### RDF/SPARQL Pipeline
```python
# Example: Structured semantic queries
SPARQL_QUERY = """
PREFIX schema: <http://schema.org/>
SELECT ?doc ?title WHERE {
    ?doc schema:about "Deep Learning" .
    ?doc schema:name ?title .
}
"""
```

**Strengths:**
- ✅ Complex relationship queries
- ✅ Logical reasoning and inference  
- ✅ Structured data with ontologies
- ✅ Deterministic, explainable results

**Use Cases:**
- Knowledge bases and semantic web
- Scientific data with rich relationships
- Compliance and governance queries
- When you need exact, explainable results

### FAISS Vector Pipeline  
```python
# Example: Semantic similarity search
query = "machine learning algorithms"
embeddings = model.encode([query])
scores, indices = faiss_index.search(embeddings, k=5)
```

**Strengths:**
- ✅ Semantic similarity matching
- ✅ Scales to billions of vectors
- ✅ Fast approximate search
- ✅ Works with unstructured data

**Use Cases:**
- Recommendation systems
- Content discovery and search
- Image/text similarity matching
- When semantic meaning is key

## 🔄 Hybrid Approaches

The most powerful solutions often combine both approaches:

1. **Two-Stage Pipeline**: FAISS for candidate retrieval → SPARQL for precise filtering
2. **Knowledge Graph Embeddings**: Embed RDF triples as vectors
3. **Metadata + Vectors**: Store structured metadata alongside vector embeddings

## 📊 Performance Comparison

| Aspect | RDF/SPARQL | FAISS |
|--------|------------|-------|
| Query Speed | Fast for simple queries | Very fast for similarity |
| Scalability | Limited (millions) | Excellent (billions) |
| Query Types | Structured/logical | Semantic similarity |
| Results | Deterministic | Approximate |
| Setup Complexity | Medium | Low-Medium |

## 🧪 Experiments to Try

### Basic Queries
```python
# RDF: Domain-based filtering
sparql_results = rdf_pipeline.sparql_query("by_domain", "Deep Learning")

# FAISS: Semantic search
faiss_results = faiss_pipeline.vector_search("neural networks", k=5)
```

### Advanced Experiments
1. **Scale Testing**: Load larger datasets (DBPedia, Wikidata)
2. **Embedding Models**: Compare different sentence transformers
3. **Hybrid Search**: Implement FAISS → SPARQL pipeline
4. **Real-time Updates**: Test insertion/update performance
5. **Domain-Specific**: Try with your own data

## 🛠️ Dependencies

### Core Requirements
```
pandas>=1.3.0          # Data manipulation
numpy>=1.21.0           # Numerical computing
```

### RDF/SPARQL Stack
```
rdflib>=6.0.0           # RDF graphs and SPARQL queries
```

### Vector Search Stack  
```
faiss-cpu>=1.7.0        # Vector similarity search
sentence-transformers   # Text embeddings
```

### Optional Enhancements
```
scikit-learn>=1.0.0     # ML utilities
matplotlib>=3.5.0       # Visualization
seaborn>=0.11.0         # Better plots
```

## 🎯 When to Use What?

### Choose RDF/SPARQL when you need:
- Complex queries with multiple relationships
- Exact matching and logical constraints  
- Explainable and deterministic results
- Integration with semantic web standards
- Rich data modeling with ontologies

### Choose FAISS when you need:
- Semantic similarity and fuzzy matching
- High-scale vector search (millions+ items)
- Fast approximate nearest neighbor search
- Working with unstructured data (text, images)
- Machine learning-powered recommendations

### Consider Hybrid when you need:
- Best of both worlds
- Initial similarity filtering + precise constraints
- Semantic search with structured metadata
- Scalable knowledge graph applications

## 🚀 Next Steps

1. **Run the demos** to understand the concepts
2. **Install full dependencies** for real implementations  
3. **Try with your own data** - what works better for your use case?
4. **Experiment with hybrid approaches** - combine both pipelines
5. **Explore advanced topics** - knowledge graph embeddings, real-time updates

## 📚 Further Reading

- [RDF 1.1 Primer](https://www.w3.org/TR/rdf11-primer/)
- [SPARQL 1.1 Query Language](https://www.w3.org/TR/sparql11-query/)  
- [FAISS Documentation](https://faiss.ai/)
- [Sentence Transformers](https://www.sbert.net/)
- [Knowledge Graph Embeddings](https://pykeen.readthedocs.io/)

Happy exploring! 🔍✨