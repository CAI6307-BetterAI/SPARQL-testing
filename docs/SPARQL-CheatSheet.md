# SPARQL Query Cheat Sheet

## Basic Structure
```sparql
PREFIX prefix: <http://namespace.uri/>

SELECT ?variable1 ?variable2
WHERE {
    ?subject ?predicate ?object .
    FILTER(?condition)
}
ORDER BY ?variable1
LIMIT 10
```

## Essential Query Types

### 1. Basic SELECT
```sparql
# Get all people and their names
PREFIX foaf: <http://xmlns.com/foaf/0.1/>

SELECT ?person ?name
WHERE {
    ?person rdf:type foaf:Person .
    ?person foaf:name ?name .
}
```

### 2. FILTER Conditions
```sparql
# People over 30 years old
SELECT ?name ?age
WHERE {
    ?person foaf:name ?name .
    ?person foaf:age ?age .
    FILTER(?age > 30)
}
```

### 3. String Matching
```sparql
# Names containing "john" (case-insensitive)
SELECT ?name
WHERE {
    ?person foaf:name ?name .
    FILTER(CONTAINS(LCASE(?name), "john"))
}
```

### 4. OPTIONAL Patterns
```sparql
# All people with optional email addresses
SELECT ?name ?email
WHERE {
    ?person foaf:name ?name .
    OPTIONAL { ?person foaf:mbox ?email }
}
```

### 5. JOINs (Multiple Patterns)
```sparql
# People and their companies
SELECT ?personName ?companyName
WHERE {
    ?person foaf:name ?personName .
    ?person ex:worksFor ?company .
    ?company ex:name ?companyName .
}
```

### 6. Aggregation
```sparql
# Count employees per company
SELECT ?company (COUNT(?person) AS ?count)
WHERE {
    ?person ex:worksFor ?company .
}
GROUP BY ?company
ORDER BY DESC(?count)
```

### 7. ASK Queries (Boolean)
```sparql
# Do any people earn over $100,000?
ASK {
    ?person ex:salary ?salary .
    FILTER(?salary > 100000)
}
```

### 8. CONSTRUCT (Create New RDF)
```sparql
# Create summary triples
CONSTRUCT {
    ?company ex:employeeCount ?count .
}
WHERE {
    SELECT ?company (COUNT(?person) AS ?count)
    WHERE {
        ?person ex:worksFor ?company .
    }
    GROUP BY ?company
}
```

## Common Filters

| Filter | Example | Description |
|--------|---------|-------------|
| `=` | `?age = 30` | Equal to |
| `!=` | `?status != "inactive"` | Not equal |
| `>`, `<` | `?salary > 50000` | Comparison |
| `>=`, `<=` | `?age >= 18` | Comparison |
| `&&` | `?age > 18 && ?age < 65` | Logical AND |
| `\|\|` | `?dept = "IT" \|\| ?dept = "Engineering"` | Logical OR |
| `!` | `!(?status = "deleted")` | Logical NOT |

## String Functions

| Function | Example | Description |
|----------|---------|-------------|
| `CONTAINS()` | `CONTAINS(?name, "John")` | String contains |
| `LCASE()` | `LCASE(?name)` | Lowercase |
| `UCASE()` | `UCASE(?name)` | Uppercase |
| `STRLEN()` | `STRLEN(?name)` | String length |
| `REGEX()` | `REGEX(?email, ".*@company\\.com")` | Regular expression |
| `STRSTARTS()` | `STRSTARTS(?name, "Dr.")` | Starts with |
| `STRENDS()` | `STRENDS(?email, ".edu")` | Ends with |

## Aggregation Functions

| Function | Example | Description |
|----------|---------|-------------|
| `COUNT()` | `COUNT(?person)` | Count items |
| `SUM()` | `SUM(?salary)` | Sum values |
| `AVG()` | `AVG(?salary)` | Average |
| `MIN()` | `MIN(?age)` | Minimum |
| `MAX()` | `MAX(?age)` | Maximum |

## Existence Checks

```sparql
# People who have email addresses
SELECT ?name
WHERE {
    ?person foaf:name ?name .
    FILTER EXISTS { ?person foaf:mbox ?email }
}

# People who don't have phone numbers
SELECT ?name
WHERE {
    ?person foaf:name ?name .
    FILTER NOT EXISTS { ?person foaf:phone ?phone }
}
```

## Date/Time Filters

```sparql
# Events in 2023
SELECT ?event ?date
WHERE {
    ?event ex:date ?date .
    FILTER(?date >= "2023-01-01"^^xsd:date && 
           ?date <= "2023-12-31"^^xsd:date)
}
```

## Pagination

```sparql
# Page 2 (items 11-20)
SELECT ?item ?name
WHERE {
    ?item ex:name ?name .
}
ORDER BY ?name
LIMIT 10
OFFSET 10
```

## Performance Tips

1. **Start with specific types**:
   ```sparql
   ?person rdf:type foaf:Person .  # Do this first
   ```

2. **Use LIMIT** for large datasets:
   ```sparql
   LIMIT 1000  # Always limit results
   ```

3. **Filter early**:
   ```sparql
   ?person ex:status "active" .  # Filter before joins
   ```

4. **Index-friendly patterns**:
   ```sparql
   # GOOD: Use indexed properties
   ?person rdf:type foaf:Person .
   
   # AVOID: Generic patterns
   ?person ?anyProperty ?anyValue .
   ```

## Common Namespaces

```sparql
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX foaf: <http://xmlns.com/foaf/0.1/>
PREFIX dc: <http://purl.org/dc/elements/1.1/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
```

## Real-World Examples

### Find researchers and their publications
```sparql
PREFIX foaf: <http://xmlns.com/foaf/0.1/>
PREFIX dc: <http://purl.org/dc/elements/1.1/>

SELECT ?authorName ?paperTitle ?year
WHERE {
    ?author rdf:type foaf:Person .
    ?author foaf:name ?authorName .
    ?paper dc:creator ?author .
    ?paper dc:title ?paperTitle .
    ?paper dc:date ?year .
}
ORDER BY ?authorName ?year
```

### Company statistics
```sparql
SELECT ?companyName 
       (COUNT(?employee) AS ?employeeCount)
       (AVG(?salary) AS ?avgSalary)
WHERE {
    ?employee ex:worksFor ?company .
    ?company ex:name ?companyName .
    ?employee ex:salary ?salary .
}
GROUP BY ?companyName
HAVING (COUNT(?employee) > 5)
ORDER BY DESC(?avgSalary)
```

This cheat sheet covers the most commonly used SPARQL patterns you'll need for coding effective queries!