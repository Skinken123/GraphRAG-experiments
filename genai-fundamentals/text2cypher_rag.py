import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase
from neo4j_graphrag.llm import OpenAILLM
from neo4j_graphrag.generation import GraphRAG
from neo4j_graphrag.retrievers import Text2CypherRetriever

# Connect to Neo4j database
driver = GraphDatabase.driver(
    os.environ["NEO4J_URI"], 
    auth=(
        os.environ["NEO4J_USERNAME"], 
        os.environ["NEO4J_PASSWORD"]
    )
)

# Create LLM 
t2c_llm=OpenAILLM(
    model_name="gpt-5-mini",
    model_params={
        "reasoning_effort": "high"
    }
)

# Cypher examples as input/query pairs
examples = [
    "USER INPUT: 'Get user ratings for a movie?' QUERY: MATCH (u:User)-[r:RATED]->(m:Movie) WHERE m.title = 'Movie Title' RETURN r.rating"
]

# Specify your own Neo4j schema
neo4j_schema = """
Node properties:
Person {name: STRING, born: INTEGER}
Movie {tagline: STRING, title: STRING, released: INTEGER, imdbRating: FLOAT}
Genre {name: STRING}
User {name: STRING}

Relationship properties:
ACTED_IN {role: STRING}
RATED {rating: INTEGER}

The relationships:
(:Person)-[:ACTED_IN]->(:Movie)
(:Person)-[:DIRECTED]->(:Movie)
(:User)-[:RATED]->(:Movie)
(:Movie)-[:IN_GENRE]->(:Genre)
"""

# Build the retriever
retriever = Text2CypherRetriever(
    driver=driver,
    llm=t2c_llm,
    neo4j_database=os.environ["NEO4J_DATABASE"],
    examples=examples,
    neo4j_schema=neo4j_schema
)

llm = OpenAILLM(model_name="gpt-5-mini")
rag = GraphRAG(retriever=retriever, llm=llm)

query_text = "Which 3 directors have the highest avg imdbRating on their movies and which movies did they direct?"

response = rag.search(
    query_text=query_text,
    return_context=True
    )

print(response.answer)
print("CYPHER :", response.retriever_result.metadata["cypher"])
print("CONTEXT:", response.retriever_result.items)

driver.close()
