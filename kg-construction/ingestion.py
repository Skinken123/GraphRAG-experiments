"""Ingest, process and chunk documents"""

# PLAN:
#
# 1. Take already exsiting /consumed parents and their exsiting chunks in the /parent_store and use for testing since its a 
# bit complicated to generate these from new text with how the ingestion process from Canvas works
#
# 2. Use and complement if needed the metadata and exsisting hierarchy of these json documents to automatically create nodes
# with instructive lables and relationships between the nodes
# If this works we could effectivly very quickly and automatically create a knowledge graph representing the structure of the 
# entire course through rules based on the metadata information extracted from the html pages and downloaded pdfs
# This could work as an information map of the course
#
# Using the available metadata we could create something like a course Ontology describing all different types of documents and how they relate
#
# 3. The next step is figuring out how to go a level below from the course structure to the actual knowledge stored in each of the 
# parent chunk nodes and how that knowledge is related to one and other. 
# How do we create relationships from the knowledge stored in lecture 1 chunks to the areas where it is used: Quiz 1 and Assginment 1? 
# How do we create relationships from the knowledge stored in lecture 1 chunks to knowledge concepts which build upon this knowledge in lecture 2 chunks?
# In general, how to create relationships between new nodes and exsisting ones in the KG?

# Notes:

# 1.
# When a modules page is fetched and processed if there are file links such as pdfs on the page they are saved to be fetched later 
# However when they are saved the orginal page that the file link was found on is not saved
# Then at a later stage all saved file links are fetched and when done so the metadata of the actual canvas file page is saved instead
# example: "canvas_url": "https://canvas.kth.se/courses/57329/files/9692000", not the page the pdf file link was found on
# ? When constructing the KG we might want to save some meta data from the page the link was found on to make relationship creation easier

# 2.
# When pages are fetched from Canvas REST API they are first put into the records folder, they are then moved to the consumed folder
# which represents entire pages (Modules, Assginment 1 etc in html -> json format) and entire files which where downloaded seperatly
# The entire page/file represented as a json in the consumed folder is then chunked into smaller parents which are stored in the parent_stores
# Each of these steps inherit metadata and are connected to each other

# 3.
# .c and .png files sit in blobs/ with matching JSONs in records/
# This happens because their file format is not in, FILE_SUFFIXES = {".pdf", ".docx", ".pptx", ".md"}, which determines which files get consumed
# These also lack the meta data of other files but if the metadata of the original page where they were found was preserved we could then link
# these types of files in the KG to their "parent page" which would allow them to be fethced by an agent at a later stage
# Additional metadata would also help contextulize pictures more as a lone .png is quite hard to connect to other content

# 4.
# What type of database will we use to store documents like images, c files etc?

# 5.
# All Canvas pages fetched are returened as HTML and converted to markdown/json and then chunked through the md_chunking.py file (with some extra metadata additions)
# skipping the entire docling pipeline and getting directly chunked. It is only the saved file links which are fetched seperatly that go through the docling pipeline