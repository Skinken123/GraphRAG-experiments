import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase

URI = os.environ["NEO4J_URI"]
AUTH = (os.environ["NEO4J_USERNAME"], os.environ["NEO4J_PASSWORD"])

# 1. Manual resource management
driver = GraphDatabase.driver(uri=URI, auth=AUTH)
try:
    driver.verify_connectivity()
    print("Connection established")
except Exception as exception:
    print(exception)
finally:
    driver.close()

# 2. with statement uses pythons built in context manager to automatically 
# close the resuource when execution leaves the with block
try:
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
        driver.verify_connectivity()
        print("Connection established")
except Exception as exception:
    print(exception)