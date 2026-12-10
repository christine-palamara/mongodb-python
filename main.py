import os
from dotenv import load_dotenv
from pathlib import Path
from connect import get_connection

# Load environment variables
load_dotenv(Path(__file__).resolve().parent / ".env")

db_name = os.getenv("DB_NAME")
collection_name = os.getenv("COLLECTION_NAME")

print(f"Database: {db_name}")
print(f"Collection: {collection_name}")

# Initializae the MongoDB client and collection
client = None

try:
    # Establish MongoDB connection
    client = get_connection()

    # Reference database and collection
    db = client[db_name]
    coll = db[collection_name]

    query = {"snip_os": "MacOS"}

    snippets = list(coll.find(query))

    if snippets:
        for snippet in snippets:
            print(f"Snippet Title: {snippet['snip_title']}")
            print(f"SnippetType: {snippet['snip_type']}")
            print(f"Operating System: {snippet['snip_os']}")
            print(f"Application: {snippet['snip_app']}")
            print(f"Action: {snippet['snip_action']}")
            print(f"Description: {snippet['snip_desc']}")
            print("-" * 40)

        print(f"Total snippets found: {len(snippets)}")

    else:
        print("No snippets found.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    if client is not None:
        client.close()