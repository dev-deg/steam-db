import pymongo
import os
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

DATABASE_URI = os.getenv('DATABASE_URI')
STEAM_DIRECTORY = os.getenv('STEAM_DIRECTORY')

def upload_json_to_mongodb():
    """
    Upload JSON data from a file to MongoDB Atlas.
    
    Database: PumpkinBones
    Collection: steamdb
    """
    
    # Validate environment variables
    if not DATABASE_URI:
        raise ValueError("DATABASE_URI is not set in .env file")
    if not STEAM_DIRECTORY:
        raise ValueError("STEAM_DIRECTORY is not set in .env file")
    
    # Check if the JSON file exists
    if not os.path.exists(STEAM_DIRECTORY):
        raise FileNotFoundError(f"JSON file not found at: {STEAM_DIRECTORY}")
    
    print(f"📂 Loading JSON file from: {STEAM_DIRECTORY}")
    
    # Load JSON data from file
    with open(STEAM_DIRECTORY, 'r', encoding='utf-8') as file:
        data = json.load(file)
    
    print(f"✅ JSON file loaded successfully!")
    
    # Connect to MongoDB Atlas
    print(f"🔌 Connecting to MongoDB Atlas...")
    client = pymongo.MongoClient(DATABASE_URI)
    
    # Access the database and collection
    db = client['PumpkinBones']
    collection = db['steamdb']
    
    print(f"📦 Connected to database: PumpkinBones, collection: steamdb")
    
    # Insert data based on its structure (array or single object)
    if isinstance(data, list):
        # If data is a list, insert many documents
        if len(data) == 0:
            print("⚠️ JSON file contains an empty array. Nothing to insert.")
            return
        
        print(f"📤 Inserting {len(data)} documents into the collection...")
        result = collection.insert_many(data)
        print(f"✅ Successfully inserted {len(result.inserted_ids)} documents!")
    elif isinstance(data, dict):
        # If data is a single object, insert one document
        print(f"📤 Inserting 1 document into the collection...")
        result = collection.insert_one(data)
        print(f"✅ Successfully inserted document with ID: {result.inserted_id}")
    else:
        raise ValueError("JSON file must contain either an array or an object")
    
    # Close the connection
    client.close()
    print("🔒 MongoDB connection closed.")
    print("🎉 Upload complete!")

if __name__ == "__main__":
    try:
        upload_json_to_mongodb()
    except Exception as e:
        print(f"❌ Error: {e}")

