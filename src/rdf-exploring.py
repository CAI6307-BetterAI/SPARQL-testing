"""
RDF/SPARQL vs FAISS Pipeline Exploration

This script compares two approaches for data querying and retrieval:
1. RDF (Resource Description Framework) with SPARQL queries for structured semantic data
2. FAISS (Facebook AI Similarity Search) with vector embeddings for similarity search

Author: Data Pipeline Explorer
Date: October 14, 2025
"""

import time
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple, Any
import json

# RDF/SPARQL related imports
try:
    from rdflib import Graph, Namespace, URIRef, Literal, BNode
    from rdflib.namespace import RDF, RDFS, FOAF, XSD
    RDF_AVAILABLE = True
except ImportError:
    print("Warning: rdflib not installed. RDF functionality will be limited.")
    RDF_AVAILABLE = False

# FAISS and embedding related imports  
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    print("Warning: faiss not installed. FAISS functionality will be limited.")
    FAISS_AVAILABLE = False

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
    print("✓ sentence-transformers successfully imported")
except ImportError as e:
    print(f"Warning: sentence-transformers not available: {e}")
    SENTENCE_TRANSFORMERS_AVAILABLE = False

class DataPipelineComparison:
    """
    Compare RDF/SPARQL and FAISS approaches for data querying and retrieval
    """
    
    def __init__(self):
        self.rdf_graph = None
        self.faiss_index = None
        self.embeddings_model = None
        self.documents = []
        self.document_metadata = []
        
    def setup_sample_data(self):
        """Create sample data for both pipelines"""
        print("Setting up sample data...")
        
        # Sample document corpus
        self.documents = [
            "Machine learning algorithms for natural language processing",
            "Deep neural networks in computer vision applications",
            "Graph databases and semantic web technologies", 
            "Vector similarity search and information retrieval",
            "Knowledge graphs for data integration",
            "Transformer models and attention mechanisms",
            "Semantic search and question answering systems",
            "Distributed computing frameworks for big data",
            "Real-time data processing and streaming analytics",
            "Statistical methods for data analysis and visualization"
        ]
        
        # Metadata for each document
        self.document_metadata = [
            {"id": i, "title": doc[:30] + "...", "domain": self._get_domain(doc), 
             "year": 2020 + (i % 5)} 
            for i, doc in enumerate(self.documents)
        ]
        
        print(f"Created {len(self.documents)} sample documents")
        
    def _get_domain(self, text: str) -> str:
        """Simple domain classification based on keywords"""
        if any(word in text.lower() for word in ["neural", "deep", "transformer", "attention"]):
            return "Deep Learning"
        elif any(word in text.lower() for word in ["graph", "semantic", "knowledge", "rdf"]):
            return "Knowledge Management"
        elif any(word in text.lower() for word in ["vector", "similarity", "search", "retrieval"]):
            return "Information Retrieval"
        elif any(word in text.lower() for word in ["data", "analytics", "statistical"]):
            return "Data Science"
        else:
            return "Computer Science"

class RDFPipeline:
    """RDF/SPARQL pipeline implementation"""
    
    def __init__(self):
        self.graph = Graph() if RDF_AVAILABLE else None
        self.namespace = Namespace("http://example.org/docs/") if RDF_AVAILABLE else None
        
    def build_knowledge_graph(self, documents: List[str], metadata: List[Dict]):
        """Build RDF knowledge graph from documents"""
        if not RDF_AVAILABLE:
            print("RDF functionality not available - install rdflib")
            return
            
        print("Building RDF knowledge graph...")
        
        # Define namespaces
        DOC = Namespace("http://example.org/docs/")
        SCHEMA = Namespace("http://schema.org/")
        
        # Add documents as RDF triples
        for i, (doc, meta) in enumerate(zip(documents, metadata)):
            doc_uri = DOC[f"doc_{i}"]
            
            # Basic document properties
            self.graph.add((doc_uri, RDF.type, SCHEMA.Document))
            self.graph.add((doc_uri, SCHEMA.text, Literal(doc)))
            self.graph.add((doc_uri, SCHEMA.name, Literal(meta["title"])))
            self.graph.add((doc_uri, SCHEMA.about, Literal(meta["domain"])))
            self.graph.add((doc_uri, SCHEMA.dateCreated, Literal(meta["year"])))
            
            # Add keyword-based relationships
            keywords = self._extract_keywords(doc)
            for keyword in keywords:
                keyword_uri = DOC[f"keyword_{keyword.replace(' ', '_')}"]
                self.graph.add((keyword_uri, RDF.type, SCHEMA.Thing))
                self.graph.add((keyword_uri, RDFS.label, Literal(keyword)))
                self.graph.add((doc_uri, SCHEMA.keywords, keyword_uri))
        
        print(f"Created RDF graph with {len(self.graph)} triples")
        
    def _extract_keywords(self, text: str) -> List[str]:
        """Simple keyword extraction"""
        keywords = ["machine learning", "neural networks", "deep learning", 
                   "natural language", "computer vision", "graph database",
                   "semantic web", "vector search", "knowledge graph",
                   "transformer", "attention", "data processing"]
        return [kw for kw in keywords if kw in text.lower()]
    
    def sparql_query(self, query_type: str, query_term: str = None) -> List[Dict]:
        """Execute SPARQL queries"""
        if not RDF_AVAILABLE or not self.graph:
            return []
            
        results = []
        
        if query_type == "by_domain":
            sparql_query = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?doc ?title ?text WHERE {{
                ?doc schema:about "{query_term}" .
                ?doc schema:name ?title .
                ?doc schema:text ?text .
            }}
            """
        elif query_type == "by_keyword":
            sparql_query = f"""
            PREFIX schema: <http://schema.org/>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?doc ?title ?text WHERE {{
                ?doc schema:keywords ?keyword .
                ?keyword rdfs:label ?label .
                FILTER(CONTAINS(LCASE(?label), "{query_term.lower()}"))
                ?doc schema:name ?title .
                ?doc schema:text ?text .
            }}
            """
        elif query_type == "by_year":
            sparql_query = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?doc ?title ?text ?year WHERE {{
                ?doc schema:dateCreated ?year .
                FILTER(?year >= {query_term})
                ?doc schema:name ?title .
                ?doc schema:text ?text .
            }}
            """
        
        try:
            query_results = self.graph.query(sparql_query)
            for row in query_results:
                results.append({
                    "document": str(row[2]) if len(row) > 2 else "",
                    "title": str(row[1]) if len(row) > 1 else "",
                    "score": 1.0  # SPARQL doesn't provide similarity scores
                })
        except Exception as e:
            print(f"SPARQL query error: {e}")
            
        return results

class FAISSPipeline:
    """FAISS vector similarity search pipeline"""
    
    def __init__(self):
        self.index = None
        self.embeddings = None
        self.documents = []
        self.model = None
        
    def build_vector_index(self, documents: List[str]):
        """Build FAISS vector index from documents"""
        if not FAISS_AVAILABLE:
            print("FAISS functionality not available - install faiss-cpu or faiss-gpu")
            return
            
        print("Building FAISS vector index...")
        self.documents = documents
        
        # Initialize embedding model
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            embeddings = self.model.encode(documents)
        else:
            # Mock embeddings for demonstration
            print("Using mock embeddings - install sentence-transformers for real embeddings")
            embeddings = np.random.rand(len(documents), 384).astype('float32')
        
        self.embeddings = embeddings.astype('float32')
        
        # Build FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for similarity
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(self.embeddings)
        self.index.add(self.embeddings)
        
        print(f"Created FAISS index with {self.index.ntotal} vectors of dimension {dimension}")
        
    def vector_search(self, query: str, k: int = 5) -> List[Dict]:
        """Perform vector similarity search"""
        if not FAISS_AVAILABLE or not self.index:
            return []
            
        # Encode query
        if SENTENCE_TRANSFORMERS_AVAILABLE and self.model:
            query_embedding = self.model.encode([query]).astype('float32')
        else:
            # Mock query embedding
            query_embedding = np.random.rand(1, self.embeddings.shape[1]).astype('float32')
        
        # Normalize query embedding
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding, k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                results.append({
                    "document": self.documents[idx],
                    "title": self.documents[idx][:30] + "...",
                    "score": float(score)
                })
        
        return results

class PipelineComparator:
    """Compare performance and results between RDF and FAISS pipelines"""
    
    def __init__(self):
        self.rdf_pipeline = RDFPipeline()
        self.faiss_pipeline = FAISSPipeline()
        self.comparison_results = {}
        
    def setup_pipelines(self, documents: List[str], metadata: List[Dict]):
        """Initialize both pipelines with the same data"""
        print("Setting up both pipelines...")
        
        # Setup RDF pipeline
        start_time = time.time()
        self.rdf_pipeline.build_knowledge_graph(documents, metadata)
        rdf_setup_time = time.time() - start_time
        
        # Setup FAISS pipeline  
        start_time = time.time()
        self.faiss_pipeline.build_vector_index(documents)
        faiss_setup_time = time.time() - start_time
        
        self.comparison_results["setup_times"] = {
            "rdf": rdf_setup_time,
            "faiss": faiss_setup_time
        }
        
        print(f"RDF setup time: {rdf_setup_time:.3f}s")
        print(f"FAISS setup time: {faiss_setup_time:.3f}s")
        
    def compare_queries(self):
        """Compare different types of queries between pipelines"""
        print("\n" + "="*50)
        print("COMPARING QUERY PERFORMANCE")
        print("="*50)
        
        # Test queries
        test_queries = [
            {"type": "semantic", "query": "machine learning algorithms", "description": "Semantic similarity search"},
            {"type": "domain", "query": "Deep Learning", "description": "Domain-based filtering"},
            {"type": "keyword", "query": "neural", "description": "Keyword matching"},
        ]
        
        for test in test_queries:
            print(f"\nQuery: {test['description']} - '{test['query']}'")
            print("-" * 40)
            
            # FAISS vector search
            if FAISS_AVAILABLE and self.faiss_pipeline.index:
                start_time = time.time()
                faiss_results = self.faiss_pipeline.vector_search(test["query"], k=3)
                faiss_time = time.time() - start_time
                
                print(f"FAISS Results ({faiss_time:.4f}s):")
                for i, result in enumerate(faiss_results[:3]):
                    print(f"  {i+1}. {result['title']} (score: {result['score']:.3f})")
            else:
                print("FAISS: Not available")
                faiss_time = 0
            
            # RDF SPARQL query
            if RDF_AVAILABLE and self.rdf_pipeline.graph:
                start_time = time.time()
                if test["type"] == "domain":
                    rdf_results = self.rdf_pipeline.sparql_query("by_domain", test["query"])
                elif test["type"] == "keyword":
                    rdf_results = self.rdf_pipeline.sparql_query("by_keyword", test["query"])
                else:
                    rdf_results = []  # SPARQL doesn't handle semantic similarity well
                rdf_time = time.time() - start_time
                
                print(f"RDF/SPARQL Results ({rdf_time:.4f}s):")
                if rdf_results:
                    for i, result in enumerate(rdf_results[:3]):
                        print(f"  {i+1}. {result['title']}")
                else:
                    print("  No results (SPARQL limited for semantic queries)")
            else:
                print("RDF/SPARQL: Not available")
                rdf_time = 0
            
    def analyze_trade_offs(self):
        """Analyze when to use each approach"""
        print("\n" + "="*60)
        print("TRADE-OFF ANALYSIS: RDF/SPARQL vs FAISS")
        print("="*60)
        
        analysis = {
            "RDF/SPARQL Strengths": [
                "✓ Excellent for structured, relationship-based queries",
                "✓ Supports complex logical reasoning and inference",
                "✓ Standard query language (SPARQL) with rich semantics", 
                "✓ Can express exact constraints and filters",
                "✓ Built-in support for ontologies and schemas",
                "✓ Deterministic and explainable results"
            ],
            "RDF/SPARQL Weaknesses": [
                "✗ Poor at fuzzy/semantic similarity matching",
                "✗ Requires structured data modeling upfront",
                "✗ Limited scalability for very large datasets",
                "✗ Query performance can degrade with complexity",
                "✗ No native support for machine learning features"
            ],
            "FAISS Strengths": [
                "✓ Excellent for semantic similarity and fuzzy matching",
                "✓ Scales to millions/billions of vectors",
                "✓ Fast approximate similarity search",
                "✓ Works with unstructured data (text, images, etc.)",
                "✓ Leverages modern ML embeddings",
                "✓ GPU acceleration support"
            ],
            "FAISS Weaknesses": [
                "✗ No support for structured queries or reasoning",
                "✗ Results are probabilistic approximations",
                "✗ Requires vector embeddings (ML models)",
                "✗ Limited filtering and constraint capabilities", 
                "✗ Black box similarity (less explainable)",
                "✗ Sensitive to embedding model quality"
            ]
        }
        
        for category, points in analysis.items():
            print(f"\n{category}:")
            for point in points:
                print(f"  {point}")
        
        print(f"\nRECOMMENDATIONS:")
        print(f"• Use RDF/SPARQL when you need:")
        print(f"  - Complex structured queries with relationships")
        print(f"  - Exact matching and logical constraints")
        print(f"  - Explainable and deterministic results")
        print(f"  - Integration with semantic web technologies")
        
        print(f"• Use FAISS when you need:")
        print(f"  - Semantic similarity and fuzzy matching")
        print(f"  - High-scale vector search (millions+ items)")
        print(f"  - Working with unstructured data")
        print(f"  - Machine learning-powered search")
        
        print(f"• Hybrid approaches:")
        print(f"  - Use both: FAISS for initial similarity, RDF for refinement")
        print(f"  - Vector databases with metadata filtering")
        print(f"  - Knowledge graph embeddings")

def main():
    """Main execution function"""
    print("RDF/SPARQL vs FAISS Pipeline Comparison")
    print("="*50)
    
    # Check available libraries
    print("\nLibrary availability:")
    print(f"  rdflib (RDF/SPARQL): {'✓' if RDF_AVAILABLE else '✗'}")
    print(f"  faiss: {'✓' if FAISS_AVAILABLE else '✗'}")  
    print(f"  sentence-transformers: {'✓' if SENTENCE_TRANSFORMERS_AVAILABLE else '✗'}")
    
    if not (RDF_AVAILABLE or FAISS_AVAILABLE):
        print("\nInstall required libraries:")
        print("  pip install rdflib faiss-cpu sentence-transformers")
        return
    
    # Initialize comparison
    comparison = DataPipelineComparison()
    comparison.setup_sample_data()
    
    # Initialize pipeline comparator
    comparator = PipelineComparator()
    comparator.setup_pipelines(comparison.documents, comparison.document_metadata)
    
    # Run comparisons
    comparator.compare_queries()
    comparator.analyze_trade_offs()
    
    print(f"\nComparison complete! Check the results above.")

if __name__ == "__main__":
    main()
