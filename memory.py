import os
import dns.resolver

# CRITICAL DNS BYPASS: Must execute before importing MongoClient
# Forces Python to bypass the local router's DNS and use Google DNS for SRV records
dns.resolver.default_resolver = dns.resolver.Resolver(configure=False)
dns.resolver.default_resolver.nameservers = ['8.8.8.8', '8.8.4.4']

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from langgraph.checkpoint.mongodb import MongoDBSaver

MONGO_URI = None
checkpointer = None
env_path = r"D:\Viora-AI-master\.env"

if os.path.exists(env_path):
    load_dotenv(env_path)
    MONGO_URI = os.getenv("MONGO_URI", "").strip()

if MONGO_URI:
    try:
        # Clean connection setup: Removed extreme timeouts and VPN TLS hacks
        client = MongoClient(MONGO_URI, server_api=ServerApi('1'))
        
        # Verify the cloud connection
        client.admin.command('ping')
        
        db = client["viora_ai"] 
        checkpointer = MongoDBSaver(db)
        print("✅ Success: MongoDB Atlas Cloud connected!")
        
    except Exception as e:
        print(f"❌ Atlas Connection Failed: {e}")
else:
    print("❌ MONGO_URI not found in .env file.")