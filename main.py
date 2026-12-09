import os
from dotenv import load_dotenv
from pathlib import Path
from connect import get_connection

# Load environment variables
load_dotenv(Path(__file__).resolve().parent / ".env")

db = os.getenv("DB_NAME")
coll = os.getenv("COLLECTION_NAME")

print(f"Database: {db}")
print(f"Collection: {coll}").  

client = None

try:
    client = get_connection()
    print(client.list_database_names())

    #query = {"title": search_str}
    
    #print(f"Searching for movie with query: {search_str}")

    #movie = coll.find_one(query)

    #if movie:
    #    print(movie["title"])
    #    print(movie["year"])
    #else:
    #    print("Movie not found.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    if client is not None:
        client.close()

