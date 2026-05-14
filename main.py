from Model import Manager
from Prompt import ManagerPrompt
from langchain_core.messages import HumanMessage, AIMessage
from Graph import Workflow
import os
from anonymizer import process_input
from dotenv import load_dotenv
import uuid
from pymongo import MongoClient  # Step 3: Import for DB check

# Step 1: Explicitly load environment from the specific root path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Re-confirming tracing setup (already in your .env, but os.environ ensures runtime priority)
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "viora-ai"

# Step 3: MongoDB Connection Test
def test_db_connection():
    try:
        # Using MONGO_URI from your .env
        client = MongoClient(os.getenv("MONGO_URI"))
        client.admin.command('ping')
        print("✅ MongoDB Connection: Success!")
    except Exception as e:
        print(f"❌ MongoDB Connection: Failed! Error: {e}")

if __name__ == "__main__":
    # Run the connection test once at startup
    test_db_connection()
    
    # Verify OpenRouter is visible to the system
    if not os.getenv("OPENROUTER_API_KEY"):
        print("⚠️ Warning: OPENROUTER_API_KEY not found in .env")

    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}
    print(f"Session ID: {thread_id}")

    while True:
        user_input = input("Human: ")
        if user_input.lower() in ["exit", "quit", "stop", "end", "close", "goodbye", "bye"]:
            print("Exiting the program.")
            break

        clean_input = process_input(user_input)

        # Step 2: The Workflow.invoke will now use the LLM configured in your 
        # Model.py/Graph.py which should be reading from these env variables.
        final_answer = Workflow.invoke(
            {
                "whole_messages": [HumanMessage(content=clean_input)],
                "instruction": "",
                "query": "",
                "task": "",     
                "image_type": "", 
                "output": "",
                "messages": []    
            },
            config=config
        )
        print("Final Answer:", final_answer["output"])