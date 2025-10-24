"""
SPARQL Query Tutorial - Complete Guide to Coding SPARQL Queries

SPARQL (SPARQL Protocol and RDF Query Language) is the standard query language
for RDF data. This tutorial covers everything from basics to advanced patterns.

Date: October 21, 2025
"""

from rdflib import Graph, Namespace, Literal, URIRef, BNode
from rdflib.namespace import RDF, RDFS, FOAF, XSD, SKOS
import json

class SPARQLTutorial:
    """Interactive SPARQL tutorial with real examples"""
    
    def __init__(self):
        self.graph = Graph()
        self.setup_sample_data()
        
    def setup_sample_data(self):
        """Create sample RDF data for learning SPARQL"""
        print("Setting up sample RDF data...")
        
        # Define namespaces
        EX = Namespace("http://example.org/")
        PERSON = Namespace("http://example.org/person/")
        ORG = Namespace("http://example.org/org/")
        
        # Add people
        alice = PERSON.alice
        bob = PERSON.bob
        charlie = PERSON.charlie
        diana = PERSON.diana
        
        # Add organizations
        acme_corp = ORG.acme_corp
        tech_inc = ORG.tech_inc
        
        # Basic person information
        self.graph.add((alice, RDF.type, FOAF.Person))
        self.graph.add((alice, FOAF.name, Literal("Alice Smith")))
        self.graph.add((alice, FOAF.age, Literal(30, datatype=XSD.integer)))
        self.graph.add((alice, EX.worksFor, acme_corp))
        self.graph.add((alice, EX.salary, Literal(75000, datatype=XSD.integer)))
        self.graph.add((alice, EX.department, Literal("Engineering")))
        
        self.graph.add((bob, RDF.type, FOAF.Person))
        self.graph.add((bob, FOAF.name, Literal("Bob Johnson")))
        self.graph.add((bob, FOAF.age, Literal(35, datatype=XSD.integer)))
        self.graph.add((bob, EX.worksFor, tech_inc))
        self.graph.add((bob, EX.salary, Literal(85000, datatype=XSD.integer)))
        self.graph.add((bob, EX.department, Literal("Marketing")))
        
        self.graph.add((charlie, RDF.type, FOAF.Person))
        self.graph.add((charlie, FOAF.name, Literal("Charlie Brown")))
        self.graph.add((charlie, FOAF.age, Literal(28, datatype=XSD.integer)))
        self.graph.add((charlie, EX.worksFor, acme_corp))
        self.graph.add((charlie, EX.salary, Literal(65000, datatype=XSD.integer)))
        self.graph.add((charlie, EX.department, Literal("Engineering")))
        
        self.graph.add((diana, RDF.type, FOAF.Person))
        self.graph.add((diana, FOAF.name, Literal("Diana Wilson")))
        self.graph.add((diana, FOAF.age, Literal(32, datatype=XSD.integer)))
        self.graph.add((diana, EX.worksFor, tech_inc))
        self.graph.add((diana, EX.salary, Literal(90000, datatype=XSD.integer)))
        self.graph.add((diana, EX.department, Literal("Engineering")))
        
        # Organization information
        self.graph.add((acme_corp, RDF.type, EX.Organization))
        self.graph.add((acme_corp, EX.name, Literal("ACME Corporation")))
        self.graph.add((acme_corp, EX.industry, Literal("Technology")))
        self.graph.add((acme_corp, EX.founded, Literal(1995, datatype=XSD.integer)))
        
        self.graph.add((tech_inc, RDF.type, EX.Organization))
        self.graph.add((tech_inc, EX.name, Literal("Tech Inc")))
        self.graph.add((tech_inc, EX.industry, Literal("Software")))
        self.graph.add((tech_inc, EX.founded, Literal(2010, datatype=XSD.integer)))
        
        # Relationships
        self.graph.add((alice, FOAF.knows, bob))
        self.graph.add((bob, FOAF.knows, alice))
        self.graph.add((charlie, FOAF.knows, alice))
        
        print(f"Created RDF graph with {len(self.graph)} triples")
        
    def lesson_1_basic_select(self):
        """Lesson 1: Basic SELECT queries"""
        print("\n" + "="*60)
        print("LESSON 1: BASIC SELECT QUERIES")
        print("="*60)
        
        print("\n1.1 SELECT ALL TRIPLES")
        print("Query: Show me everything in the graph")
        query = """
        SELECT ?subject ?predicate ?object
        WHERE {
            ?subject ?predicate ?object .
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print(f"Results: {len(results)} triples")
        for i, (s, p, o) in enumerate(results[:3]):  # Show first 3
            print(f"  {i+1}. {s} {p} {o}")
        if len(results) > 3:
            print(f"  ... and {len(results)-3} more")
        
        print("\n1.2 SELECT SPECIFIC PROPERTIES")
        print("Query: Get all names")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        
        SELECT ?person ?name
        WHERE {
            ?person foaf:name ?name .
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for person, name in results:
            print(f"  • {name}")
            
        print("\n1.3 SELECT WITH TYPE FILTERING")
        print("Query: Get all people (using rdf:type)")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        
        SELECT ?person ?name
        WHERE {
            ?person rdf:type foaf:Person .
            ?person foaf:name ?name .
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for person, name in results:
            print(f"  • {name}")
    
    def lesson_2_filtering_and_operators(self):
        """Lesson 2: FILTER clauses and operators"""
        print("\n" + "="*60)
        print("LESSON 2: FILTERING AND OPERATORS")
        print("="*60)
        
        print("\n2.1 NUMERIC FILTERS")
        print("Query: People over 30 years old")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?name ?age
        WHERE {
            ?person foaf:name ?name .
            ?person foaf:age ?age .
            FILTER(?age > 30)
        }
        ORDER BY ?age
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for name, age in results:
            print(f"  • {name}: {age} years old")
            
        print("\n2.2 STRING FILTERS")
        print("Query: Names containing 'a' (case-insensitive)")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        
        SELECT ?name
        WHERE {
            ?person foaf:name ?name .
            FILTER(CONTAINS(LCASE(?name), "a"))
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for (name,) in results:
            print(f"  • {name}")
            
        print("\n2.3 RANGE FILTERS")
        print("Query: Salaries between 70,000 and 80,000")
        query = """
        PREFIX ex: <http://example.org/>
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        
        SELECT ?name ?salary
        WHERE {
            ?person foaf:name ?name .
            ?person ex:salary ?salary .
            FILTER(?salary >= 70000 && ?salary <= 80000)
        }
        ORDER BY ?salary
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for name, salary in results:
            print(f"  • {name}: ${int(salary):,}")
    
    def lesson_3_joins_and_paths(self):
        """Lesson 3: Joins and property paths"""
        print("\n" + "="*60)
        print("LESSON 3: JOINS AND PROPERTY PATHS")
        print("="*60)
        
        print("\n3.1 SIMPLE JOINS")
        print("Query: People and their companies")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?personName ?companyName
        WHERE {
            ?person foaf:name ?personName .
            ?person ex:worksFor ?company .
            ?company ex:name ?companyName .
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for person_name, company_name in results:
            print(f"  • {person_name} works for {company_name}")
            
        print("\n3.2 COMPLEX JOINS WITH FILTERS")
        print("Query: Engineers earning over $70,000 and their companies")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?name ?salary ?company ?department
        WHERE {
            ?person foaf:name ?name .
            ?person ex:salary ?salary .
            ?person ex:department ?department .
            ?person ex:worksFor ?org .
            ?org ex:name ?company .
            FILTER(?salary > 70000 && ?department = "Engineering")
        }
        ORDER BY DESC(?salary)
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for name, salary, company, dept in results:
            print(f"  • {name}: ${int(salary):,} at {company} ({dept})")
            
        print("\n3.3 PROPERTY PATHS")
        print("Query: Who knows whom (using foaf:knows)")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        
        SELECT ?person1Name ?person2Name
        WHERE {
            ?person1 foaf:name ?person1Name .
            ?person1 foaf:knows ?person2 .
            ?person2 foaf:name ?person2Name .
        }
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for name1, name2 in results:
            print(f"  • {name1} knows {name2}")
    
    def lesson_4_optional_and_union(self):
        """Lesson 4: OPTIONAL and UNION patterns"""
        print("\n" + "="*60)
        print("LESSON 4: OPTIONAL AND UNION PATTERNS")
        print("="*60)
        
        print("\n4.1 OPTIONAL PATTERNS")
        print("Query: All people with their salaries (if available)")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?name ?salary
        WHERE {
            ?person foaf:name ?name .
            OPTIONAL { ?person ex:salary ?salary }
        }
        ORDER BY ?name
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for row in results:
            name = row[0]
            salary = row[1] if row[1] else "Not specified"
            print(f"  • {name}: {salary}")
            
        print("\n4.2 MULTIPLE OPTIONAL PATTERNS")
        print("Query: People with optional age and department")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?name ?age ?department
        WHERE {
            ?person foaf:name ?name .
            OPTIONAL { ?person foaf:age ?age }
            OPTIONAL { ?person ex:department ?department }
        }
        ORDER BY ?name
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for row in results:
            name = row[0]
            age = row[1] if row[1] else "Unknown"
            dept = row[2] if row[2] else "Unknown"
            print(f"  • {name}: {age} years old, {dept} department")
    
    def lesson_5_aggregation(self):
        """Lesson 5: Aggregation functions"""
        print("\n" + "="*60)
        print("LESSON 5: AGGREGATION FUNCTIONS")
        print("="*60)
        
        print("\n5.1 COUNT")
        print("Query: How many people work at each company?")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?companyName (COUNT(?person) AS ?employeeCount)
        WHERE {
            ?person ex:worksFor ?company .
            ?company ex:name ?companyName .
        }
        GROUP BY ?companyName
        ORDER BY DESC(?employeeCount)
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for company, count in results:
            print(f"  • {company}: {count} employees")
            
        print("\n5.2 AVG, MIN, MAX")
        print("Query: Average, minimum, and maximum salary by department")
        query = """
        PREFIX ex: <http://example.org/>
        
        SELECT ?department 
               (AVG(?salary) AS ?avgSalary)
               (MIN(?salary) AS ?minSalary) 
               (MAX(?salary) AS ?maxSalary)
               (COUNT(?person) AS ?peopleCount)
        WHERE {
            ?person ex:department ?department .
            ?person ex:salary ?salary .
        }
        GROUP BY ?department
        ORDER BY DESC(?avgSalary)
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for dept, avg_sal, min_sal, max_sal, count in results:
            print(f"  • {dept}:")
            print(f"    - Average: ${float(avg_sal):,.0f}")
            print(f"    - Range: ${int(min_sal):,} - ${int(max_sal):,}")
            print(f"    - People: {count}")
    
    def lesson_6_advanced_patterns(self):
        """Lesson 6: Advanced SPARQL patterns"""
        print("\n" + "="*60)
        print("LESSON 6: ADVANCED PATTERNS")
        print("="*60)
        
        print("\n6.1 CONSTRUCT QUERIES")
        print("Query: Create new triples showing company statistics")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        CONSTRUCT {
            ?company ex:hasEmployeeCount ?count .
            ?company ex:hasAvgSalary ?avgSalary .
        }
        WHERE {
            SELECT ?company (COUNT(?person) AS ?count) (AVG(?salary) AS ?avgSalary)
            WHERE {
                ?person ex:worksFor ?company .
                ?person ex:salary ?salary .
            }
            GROUP BY ?company
        }
        """
        print("SPARQL:")
        print(query)
        constructed_graph = self.graph.query(query)
        print("Results: New RDF triples created")
        for triple in constructed_graph:
            print(f"  • {triple}")
            
        print("\n6.2 ASK QUERIES (Boolean)")
        print("Query: Are there any people earning over $80,000?")
        query = """
        PREFIX ex: <http://example.org/>
        
        ASK {
            ?person ex:salary ?salary .
            FILTER(?salary > 80000)
        }
        """
        print("SPARQL:")
        print(query)
        result = self.graph.query(query)
        answer = bool(result)
        print(f"Answer: {answer}")
        
        print("\n6.3 SUBQUERIES")
        print("Query: People earning above average salary")
        query = """
        PREFIX foaf: <http://xmlns.com/foaf/0.1/>
        PREFIX ex: <http://example.org/>
        
        SELECT ?name ?salary ?avgSalary
        WHERE {
            ?person foaf:name ?name .
            ?person ex:salary ?salary .
            {
                SELECT (AVG(?sal) AS ?avgSalary)
                WHERE {
                    ?p ex:salary ?sal .
                }
            }
            FILTER(?salary > ?avgSalary)
        }
        ORDER BY DESC(?salary)
        """
        print("SPARQL:")
        print(query)
        results = list(self.graph.query(query))
        print("Results:")
        for name, salary, avg_salary in results:
            print(f"  • {name}: ${int(salary):,} (avg: ${float(avg_salary):,.0f})")
    
    def lesson_7_practical_patterns(self):
        """Lesson 7: Practical query patterns you'll use often"""
        print("\n" + "="*60)
        print("LESSON 7: PRACTICAL QUERY PATTERNS")
        print("="*60)
        
        patterns = {
            "Find by Type": """
            # Get all instances of a specific type
            SELECT ?item ?name
            WHERE {
                ?item rdf:type ex:YourType .
                ?item ex:name ?name .
            }
            """,
            
            "Search by String": """
            # Case-insensitive string search
            SELECT ?item ?name
            WHERE {
                ?item ex:name ?name .
                FILTER(CONTAINS(LCASE(?name), LCASE("search term")))
            }
            """,
            
            "Pagination": """
            # Limit results and use offset for pagination
            SELECT ?item ?name
            WHERE {
                ?item ex:name ?name .
            }
            ORDER BY ?name
            LIMIT 10
            OFFSET 0
            """,
            
            "Date Ranges": """
            # Filter by date ranges
            SELECT ?event ?date
            WHERE {
                ?event ex:happenedOn ?date .
                FILTER(?date >= "2020-01-01"^^xsd:date && 
                       ?date <= "2023-12-31"^^xsd:date)
            }
            """,
            
            "Existence Check": """
            # Check if property exists
            SELECT ?person ?name
            WHERE {
                ?person foaf:name ?name .
                FILTER EXISTS { ?person ex:hasEmail ?email }
            }
            """,
            
            "Non-existence Check": """
            # Check if property doesn't exist
            SELECT ?person ?name
            WHERE {
                ?person foaf:name ?name .
                FILTER NOT EXISTS { ?person ex:hasEmail ?email }
            }
            """
        }
        
        for pattern_name, query in patterns.items():
            print(f"\n{pattern_name.upper()}:")
            print(query)
    
    def lesson_8_performance_tips(self):
        """Lesson 8: Performance optimization tips"""
        print("\n" + "="*60)
        print("LESSON 8: PERFORMANCE OPTIMIZATION TIPS")
        print("="*60)
        
        tips = [
            ("Use specific types first", """
            # GOOD: Filter by type early
            SELECT ?person ?name
            WHERE {
                ?person rdf:type foaf:Person .  # Specific type first
                ?person foaf:name ?name .
            }
            
            # AVOID: Generic patterns first
            SELECT ?person ?name  
            WHERE {
                ?person ?prop ?value .          # Too generic
                ?person rdf:type foaf:Person .
                ?person foaf:name ?name .
            }
            """),
            
            ("Limit result sets", """
            # Always use LIMIT for large datasets
            SELECT ?item
            WHERE {
                ?item rdf:type ex:SomeType .
            }
            LIMIT 1000  # Prevent timeout
            """),
            
            ("Use FILTER efficiently", """
            # GOOD: Filter early and on indexed properties
            SELECT ?person ?name
            WHERE {
                ?person rdf:type foaf:Person .
                ?person ex:status "active" .    # Filter early
                ?person foaf:name ?name .
            }
            
            # AVOID: Complex filters on computed values
            SELECT ?person ?name
            WHERE {
                ?person foaf:name ?name .
                FILTER(STRLEN(?name) > 10)      # Expensive computation
            }
            """),
            
            ("Optimize JOIN order", """
            # GOOD: Start with most selective patterns
            SELECT ?person ?company
            WHERE {
                ?person ex:department "Engineering" .  # Most selective
                ?person ex:worksFor ?company .
                ?person foaf:name ?name .
            }
            """),
            
            ("Use OPTIONAL wisely", """
            # GOOD: OPTIONAL for truly optional data
            SELECT ?person ?name ?phone
            WHERE {
                ?person foaf:name ?name .
                OPTIONAL { ?person ex:phone ?phone }
            }
            
            # AVOID: Multiple complex OPTIONALs
            """)
        ]
        
        for tip_title, example in tips:
            print(f"\n{tip_title.upper()}:")
            print(example)
    
    def run_all_lessons(self):
        """Run all SPARQL lessons"""
        print("SPARQL Query Tutorial - Complete Guide")
        print("=" * 50)
        print("Learning how to write effective SPARQL queries")
        
        self.lesson_1_basic_select()
        self.lesson_2_filtering_and_operators()
        self.lesson_3_joins_and_paths()
        self.lesson_4_optional_and_union()
        self.lesson_5_aggregation()
        self.lesson_6_advanced_patterns()
        self.lesson_7_practical_patterns()
        self.lesson_8_performance_tips()
        
        print(f"\n" + "="*60)
        print("SPARQL QUICK REFERENCE")
        print("="*60)
        
        reference = """
        Basic Structure:
        PREFIX ns: <http://namespace.uri/>
        
        SELECT ?var1 ?var2
        WHERE {
            ?subject ?predicate ?object .
            FILTER(?condition)
        }
        ORDER BY ?var1
        LIMIT 10
        
        Key Clauses:
        • SELECT - Choose variables to return
        • WHERE - Graph patterns to match
        • FILTER - Conditions to apply  
        • OPTIONAL - Optional patterns
        • GROUP BY - Group results
        • ORDER BY - Sort results
        • LIMIT/OFFSET - Pagination
        
        Common Functions:
        • CONTAINS() - String contains
        • LCASE()/UCASE() - Case conversion
        • STRLEN() - String length
        • REGEX() - Regular expressions
        • COUNT()/AVG()/MIN()/MAX() - Aggregation
        • EXISTS/NOT EXISTS - Check existence
        
        Operators:
        • = != < > <= >= - Comparison
        • && || ! - Logical
        • + - * / - Arithmetic
        • BOUND() - Check if variable bound
        """
        print(reference)

def main():
    """Run the SPARQL tutorial"""
    try:
        tutorial = SPARQLTutorial()
        tutorial.run_all_lessons()
    except ImportError:
        print("Error: rdflib not installed")
        print("Install with: pip install rdflib")

if __name__ == "__main__":
    main()