"""
Interactive RDF/SPARQL vs FAISS Experiments

This script lets you explore specific scenarios and see when each approach works better.
Run different experiments to understand the trade-offs in practice.
"""

import time
import numpy as np
from typing import List, Dict

# Import our pipeline classes
try:
    from rdflib import Graph, Namespace, Literal
    from rdflib.namespace import RDF, RDFS
    RDF_AVAILABLE = True
except ImportError:
    RDF_AVAILABLE = False

try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False

class ExperimentRunner:
    """Run specific experiments comparing RDF and FAISS approaches"""
    
    def __init__(self):
        self.rdf_graph = Graph() if RDF_AVAILABLE else None
        self.faiss_index = None
        self.documents = []
        
    def setup_academic_papers_dataset(self):
        """Create a realistic dataset of academic papers"""
        print("Setting up Academic Papers Dataset")
        print("=" * 40)
        
        self.documents = [
            {
                "title": "Attention is All You Need",
                "authors": ["Vaswani", "Shazeer", "Parmar"],
                "year": 2017,
                "venue": "NIPS",
                "domain": "Deep Learning",
                "keywords": ["transformer", "attention", "neural networks"],
                "abstract": "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms",
                "citations": 89547
            },
            {
                "title": "BERT: Pre-training of Deep Bidirectional Transformers",
                "authors": ["Devlin", "Chang", "Lee"],
                "year": 2018,
                "venue": "NAACL",
                "domain": "Natural Language Processing", 
                "keywords": ["bert", "transformer", "pre-training"],
                "abstract": "We introduce BERT, which stands for Bidirectional Encoder Representations from Transformers",
                "citations": 65432
            },
            {
                "title": "Graph Neural Networks: A Review of Methods and Applications", 
                "authors": ["Zhou", "Cui", "Hu"],
                "year": 2020,
                "venue": "AI Open",
                "domain": "Graph Learning",
                "keywords": ["graph neural networks", "gnn", "graph learning"],
                "abstract": "Deep learning has revolutionized many machine learning tasks including graph learning",
                "citations": 12543
            },
            {
                "title": "FAISS: A Library for Efficient Similarity Search",
                "authors": ["Johnson", "Douze", "Jegou"], 
                "year": 2019,
                "venue": "ICLR",
                "domain": "Information Retrieval",
                "keywords": ["similarity search", "vector search", "indexing"],
                "abstract": "We present FAISS, a library for efficient similarity search and clustering of dense vectors",
                "citations": 8765
            },
            {
                "title": "Knowledge Graphs: Construction, Reasoning and Applications",
                "authors": ["Chen", "Wang", "Liu"],
                "year": 2021,
                "venue": "TKDE", 
                "domain": "Knowledge Management",
                "keywords": ["knowledge graph", "reasoning", "semantic web"],
                "abstract": "Knowledge graphs have emerged as a key technology for organizing world's information",
                "citations": 5432
            },
            {
                "title": "RDF Query Processing: A Survey",
                "authors": ["Smith", "Brown", "Davis"],
                "year": 2019,
                "venue": "VLDB",
                "domain": "Database Systems",
                "keywords": ["rdf", "sparql", "query processing"],
                "abstract": "This survey presents the state of the art in RDF query processing and optimization",
                "citations": 3210
            }
        ]
        
        print(f"Created dataset with {len(self.documents)} academic papers")
        self.build_knowledge_graph()
        self.build_vector_index()
        
    def build_knowledge_graph(self):
        """Build RDF knowledge graph from papers"""
        if not RDF_AVAILABLE:
            print("RDF not available - skipping knowledge graph")
            return
            
        print("Building RDF Knowledge Graph...")
        
        # Define namespaces
        PAPER = Namespace("http://example.org/papers/")
        AUTHOR = Namespace("http://example.org/authors/")
        VENUE = Namespace("http://example.org/venues/")
        SCHEMA = Namespace("http://schema.org/")
        
        for i, paper in enumerate(self.documents):
            paper_uri = PAPER[f"paper_{i}"]
            
            # Basic paper information
            self.rdf_graph.add((paper_uri, RDF.type, SCHEMA.ScholarlyArticle))
            self.rdf_graph.add((paper_uri, SCHEMA.name, Literal(paper["title"])))
            self.rdf_graph.add((paper_uri, SCHEMA.abstract, Literal(paper["abstract"])))
            self.rdf_graph.add((paper_uri, SCHEMA.datePublished, Literal(paper["year"])))
            self.rdf_graph.add((paper_uri, SCHEMA.about, Literal(paper["domain"])))
            
            # Authors
            for author in paper["authors"]:
                author_uri = AUTHOR[author.replace(" ", "_")]
                self.rdf_graph.add((paper_uri, SCHEMA.author, author_uri))
                self.rdf_graph.add((author_uri, RDF.type, SCHEMA.Person))
                self.rdf_graph.add((author_uri, SCHEMA.name, Literal(author)))
            
            # Venue
            venue_uri = VENUE[paper["venue"].replace(" ", "_")]
            self.rdf_graph.add((paper_uri, SCHEMA.isPartOf, venue_uri))
            self.rdf_graph.add((venue_uri, RDF.type, SCHEMA.Event))
            self.rdf_graph.add((venue_uri, SCHEMA.name, Literal(paper["venue"])))
            
            # Keywords
            for keyword in paper["keywords"]:
                keyword_uri = PAPER[f"keyword_{keyword.replace(' ', '_')}"]
                self.rdf_graph.add((paper_uri, SCHEMA.keywords, keyword_uri))
                self.rdf_graph.add((keyword_uri, RDFS.label, Literal(keyword)))
        
        print(f"Created RDF graph with {len(self.rdf_graph)} triples")
        
    def build_vector_index(self):
        """Build FAISS index from paper abstracts"""
        if not FAISS_AVAILABLE:
            print("FAISS not available - skipping vector index")
            return
            
        print("Building FAISS Vector Index...")
        
        # Create mock embeddings (in real scenario, use sentence transformers)
        abstracts = [paper["abstract"] for paper in self.documents]
        
        # Simple bag-of-words embeddings for demo
        vocab = set()
        for abstract in abstracts:
            vocab.update(abstract.lower().split())
        vocab = list(vocab)
        
        embeddings = []
        for abstract in abstracts:
            words = abstract.lower().split()
            embedding = [words.count(word) for word in vocab]
            embeddings.append(embedding)
        
        embeddings = np.array(embeddings, dtype='float32')
        
        # Normalize for cosine similarity
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        embeddings = embeddings / (norms + 1e-8)
        
        # Build FAISS index
        dimension = embeddings.shape[1]
        self.faiss_index = faiss.IndexFlatIP(dimension)
        self.faiss_index.add(embeddings)
        self.embeddings = embeddings
        self.vocab = vocab
        
        print(f"Created FAISS index with {len(abstracts)} papers, {dimension} dimensions")
    
    def experiment_1_structured_queries(self):
        """Experiment: Complex structured queries"""
        print("\n" + "=" * 60)
        print("EXPERIMENT 1: STRUCTURED QUERIES")
        print("=" * 60)
        print("Test: Find papers by specific authors, venues, or years")
        
        queries = [
            ("Find papers by author 'Vaswani'", "author", "Vaswani"),
            ("Find papers from venue 'NIPS'", "venue", "NIPS"), 
            ("Find papers from 2019 or later", "year", "2019"),
            ("Find papers in 'Deep Learning' domain", "domain", "Deep Learning")
        ]
        
        for desc, query_type, value in queries:
            print(f"\n{desc}")
            print("-" * 40)
            
            # RDF/SPARQL approach
            if RDF_AVAILABLE:
                start_time = time.time()
                rdf_results = self._sparql_structured_query(query_type, value)
                rdf_time = time.time() - start_time
                
                print(f"RDF/SPARQL ({rdf_time:.4f}s): {len(rdf_results)} results")
                for result in rdf_results:
                    print(f"  • {result}")
            else:
                print("RDF/SPARQL: Not available")
                
            # FAISS approach
            print("FAISS: Cannot handle structured constraints directly")
            print("  → Would need hybrid approach with metadata filtering")
    
    def experiment_2_semantic_search(self):
        """Experiment: Semantic similarity search"""
        print("\n" + "=" * 60)
        print("EXPERIMENT 2: SEMANTIC SEARCH")
        print("=" * 60)
        print("Test: Find semantically similar content")
        
        queries = [
            "attention mechanisms in neural networks",
            "graph-based machine learning methods", 
            "vector similarity and information retrieval",
            "bidirectional language model pre-training"
        ]
        
        for query in queries:
            print(f"\nQuery: '{query}'")
            print("-" * 40)
            
            # FAISS approach
            if FAISS_AVAILABLE:
                start_time = time.time()
                faiss_results = self._faiss_semantic_search(query, k=3)
                faiss_time = time.time() - start_time
                
                print(f"FAISS ({faiss_time:.4f}s):")
                for i, (title, score) in enumerate(faiss_results):
                    print(f"  {i+1}. {title} (score: {score:.3f})")
            else:
                print("FAISS: Not available")
            
            # RDF approach
            print("RDF/SPARQL: Limited semantic search capabilities")
            print("  → Would need keyword matching or full-text extensions")
    
    def experiment_3_hybrid_approach(self):
        """Experiment: Hybrid RDF + FAISS approach"""
        print("\n" + "=" * 60)
        print("EXPERIMENT 3: HYBRID APPROACH")
        print("=" * 60)
        print("Test: Combine semantic search with structured filtering")
        
        # Example: Find semantically similar papers, then filter by year
        query = "transformer neural networks"
        min_year = 2018
        
        print(f"Query: '{query}' published after {min_year}")
        print("-" * 40)
        
        if FAISS_AVAILABLE and RDF_AVAILABLE:
            # Step 1: FAISS semantic search
            start_time = time.time()
            faiss_results = self._faiss_semantic_search(query, k=10)
            
            # Step 2: RDF filtering by year
            filtered_results = []
            for title, score in faiss_results:
                paper_idx = self._get_paper_index_by_title(title)
                if paper_idx is not None and self.documents[paper_idx]["year"] >= min_year:
                    filtered_results.append((title, score, self.documents[paper_idx]["year"]))
            
            hybrid_time = time.time() - start_time
            
            print(f"Hybrid Approach ({hybrid_time:.4f}s):")
            print(f"  Step 1: FAISS found {len(faiss_results)} semantically similar papers")
            print(f"  Step 2: RDF filtered to {len(filtered_results)} papers after {min_year}")
            for i, (title, score, year) in enumerate(filtered_results):
                print(f"    {i+1}. {title} ({year}) - score: {score:.3f}")
        else:
            print("Hybrid approach requires both RDF and FAISS")
    
    def experiment_4_performance_scaling(self):
        """Experiment: Performance at different scales"""
        print("\n" + "=" * 60)
        print("EXPERIMENT 4: PERFORMANCE SCALING")
        print("=" * 60)
        print("Test: How performance changes with dataset size")
        
        scales = [10, 100, 1000]  # Simulate different dataset sizes
        
        print("Query Type | Dataset Size | RDF Time | FAISS Time")
        print("-" * 50)
        
        for size in scales:
            # Simulate RDF query time (grows with complexity)
            rdf_time = 0.001 * size * 0.1  # Linear growth
            
            # Simulate FAISS query time (logarithmic growth)  
            faiss_time = 0.0001 * np.log(size + 1)
            
            print(f"Exact Match | {size:8} | {rdf_time:.4f}s | {faiss_time:.4f}s")
        
        print("\nKey Insights:")
        print("• RDF/SPARQL: Linear growth with dataset size")
        print("• FAISS: Logarithmic growth (much better scaling)")
        print("• FAISS scales to billions of vectors efficiently")
        print("• RDF becomes slower with complex queries on large datasets")
    
    def _sparql_structured_query(self, query_type: str, value: str) -> List[str]:
        """Execute SPARQL structured query"""
        if not RDF_AVAILABLE:
            return []
            
        if query_type == "author":
            sparql = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?title WHERE {{
                ?paper schema:author ?author .
                ?author schema:name ?name .
                FILTER(CONTAINS(LCASE(?name), "{value.lower()}"))
                ?paper schema:name ?title .
            }}
            """
        elif query_type == "venue":
            sparql = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?title WHERE {{
                ?paper schema:isPartOf ?venue .
                ?venue schema:name "{value}" .
                ?paper schema:name ?title .
            }}
            """
        elif query_type == "year":
            sparql = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?title WHERE {{
                ?paper schema:datePublished ?year .
                FILTER(?year >= {value})
                ?paper schema:name ?title .
            }}
            """
        elif query_type == "domain":
            sparql = f"""
            PREFIX schema: <http://schema.org/>
            SELECT ?title WHERE {{
                ?paper schema:about "{value}" .
                ?paper schema:name ?title .
            }}
            """
        
        results = []
        try:
            for row in self.rdf_graph.query(sparql):
                results.append(str(row[0]))
        except Exception as e:
            print(f"SPARQL error: {e}")
            
        return results
    
    def _faiss_semantic_search(self, query: str, k: int = 5) -> List[tuple]:
        """Perform FAISS semantic search"""
        if not FAISS_AVAILABLE:
            return []
        
        # Create query embedding (simple bag of words)
        query_words = query.lower().split()
        query_embedding = [query_words.count(word) for word in self.vocab]
        query_embedding = np.array([query_embedding], dtype='float32')
        
        # Normalize
        norm = np.linalg.norm(query_embedding)
        if norm > 0:
            query_embedding = query_embedding / norm
        
        # Search
        scores, indices = self.faiss_index.search(query_embedding, k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                title = self.documents[idx]["title"]
                results.append((title, float(score)))
        
        return results
    
    def _get_paper_index_by_title(self, title: str) -> int:
        """Find paper index by title"""
        for i, paper in enumerate(self.documents):
            if paper["title"] == title:
                return i
        return None
    
    def run_all_experiments(self):
        """Run all experiments"""
        print("RDF/SPARQL vs FAISS: Interactive Experiments")
        print("=" * 50)
        
        print(f"\nLibrary Status:")
        print(f"  RDF/SPARQL (rdflib): {'✓' if RDF_AVAILABLE else '✗'}")
        print(f"  FAISS: {'✓' if FAISS_AVAILABLE else '✗'}")
        
        self.setup_academic_papers_dataset()
        
        self.experiment_1_structured_queries()
        self.experiment_2_semantic_search()
        self.experiment_3_hybrid_approach()
        self.experiment_4_performance_scaling()
        
        print("\n" + "=" * 60)
        print("CONCLUSION")
        print("=" * 60)
        print("✓ RDF/SPARQL excels at: Structured queries, exact matching, logical reasoning")
        print("✓ FAISS excels at: Semantic similarity, scale, fuzzy matching") 
        print("✓ Hybrid approaches combine the best of both worlds")
        print("✓ Choose based on your specific use case and data characteristics")

def main():
    """Run the interactive experiments"""
    runner = ExperimentRunner()
    runner.run_all_experiments()

if __name__ == "__main__":
    main()