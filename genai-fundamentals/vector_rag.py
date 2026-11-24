import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase
from neo4j_graphrag.embeddings.openai import OpenAIEmbeddings
from neo4j_graphrag.retrievers import VectorRetriever
from neo4j_graphrag.llm import OpenAILLM
from neo4j_graphrag.generation import GraphRAG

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

# Create retriever
retriever = VectorRetriever(
    driver,
    neo4j_database=os.getenv("NEO4J_DATABASE"),
    index_name="moviePlots",
    embedder=embedder,
    return_properties=["title", "plot", "imdbRating"],
)

# Create the LLM
llm = OpenAILLM(
    model_name="gpt-5-mini",
    model_params={
        "reasoning_effort": "low"
    },
)
# Create GraphRAG pipeline
rag = GraphRAG(retriever=retriever, llm=llm)
# Search 
response = rag.search(
    query_text="Find space movies and rank them with the highest score first", 
    retriever_config={"top_k":7}, 
    return_context=True
)

print(response.answer)
#print("CONTEXT:", response.retriever_result.items)
# CLose the database connection
driver.close()