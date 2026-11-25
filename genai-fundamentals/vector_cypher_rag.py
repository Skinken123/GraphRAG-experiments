from nt import environ
import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase
from neo4j_graphrag.embeddings.openai import OpenAIEmbeddings
from neo4j_graphrag.llm import OpenAILLM
from neo4j_graphrag.generation import GraphRAG
from neo4j_graphrag.retrievers import VectorCypherRetriever

# Connect to Neo4j database
driver = GraphDatabase.driver(
    os.environ["NEO4J_URI"], 
    auth=(
        os.environ["NEO4J_USERNAME"], 
        os.environ["NEO4J_PASSWORD"]
    )
)

# Create embedder
embedder = OpenAIEmbeddings(model="text-embedding-ada-002")

# Define retrieval query
retrieval_query = """ 
MATCH (node)<-[r:RATED]-()
RETURN
  node.title AS title, node.plot AS plot, score AS similarityScore,
  collect { MATCH (node)-[:IN_GENRE]->(g) RETURN g.name } as genres,
  collect { MATCH (node)<-[:ACTED_IN]-(a) RETURN a.name } as actors,
  collect { MATCH (node)<-[:DIRECTED]-(d) RETURN d.name} as director,
  avg(r.rating) as userRating
ORDER BY userRating DESC
"""

# Create retriever
retriever = VectorCypherRetriever(
    driver=driver, 
    index_name="moviePlots", 
    retrieval_query=retrieval_query, 
    embedder=embedder, 
    neo4j_database=os.environ["NEO4J_DATABASE"]
)

#  Create the LLM
llm = OpenAILLM(model_name="gpt-5-mini")

# Create GraphRAG pipeline
rag = GraphRAG(retriever=retriever, llm=llm)

# Search
query_text = "Tell me about the highest rated space movies"

response = rag.search(
    query_text=query_text, 
    retriever_config={"top_k": 10},
    return_context=True
)

print(response.answer)
#print("CONTEXT:", response.retriever_result.items)

# Close the database connection
driver.close()