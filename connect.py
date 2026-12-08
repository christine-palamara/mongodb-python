import os
import pathlib
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# Load environment variables
load_dotenv(pathlib.Path(__file__).resolve().parent / ".env", override=True)


def get_connection():
    uri = os.getenv("MONGODB_URI")

    if not uri:
        raise ValueError("MONGODB_URI is not set")

    client = None

    try:
        client = MongoClient(
            uri,
            serverSelectionTimeoutMS=5000
        )

        client.admin.command("ping")
        print("Connected to MongoDB successfully!")
        return client

    except PyMongoError:
        if client is not None:
            client.close()
        raise


# Test connection when executed directly
if __name__ == "__main__":
    try:
        client = get_connection()
        print("Connection test successful.")
        client.close()
    except (PyMongoError, ValueError) as e:
        print(f"Connection failed: {e}")
