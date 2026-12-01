from mem0 import Memory
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing from .env")


# Mem0 Configuration
config = {
    "embedder" : {
        "provider" : "openai",
        "config" : {
            "api_key" : OPENAI_API_KEY,
            "model" : "text-embedding-3-small"
        }
    },
    
    "llm" : {
        "provider" : "openai",
        "config" : {
            "api_key" : OPENAI_API_KEY,
            "model" : "gpt-4.1",
            "temperature" : 0
        }
    },
    
    "vector_store" : {
        "provider" : "qdrant",
        "config" : {
            "collection_name" : "mem0_memories",
            "host" : "localhost",
            "port" : 6333,
            "embedding_model_dims" : 1536
        }
    },
    
    "graph_store" : {
        "provider" : "neo4j",
        "config" : {
            "url": os.getenv("NEO_CONNECTION_URI"),
            "username" : os.getenv("NEO_USERNAME"),
            "password" : os.getenv("NEO_PASSWORD")
        }
    },
    "enable_graph" : True
}


# Initialize Mem0
mem_client = Memory.from_config(config)


print("Mem0 initialized Successfully")



messages = [
    {
        "role": "user",
        "content": "My name is Purnesh."
    },
    {
        "role": "user",
        "content": "I am a Python developer."
    },
    {
        "role": "user",
        "content": "I use FastAPI for backend development."
    },
    {
        "role": "user",
        "content": "I am learning Generative AI and RAG."
    }
]

# Add memories
result = mem_client.add(
    messages,
    user_id="purnesh"
)

print("\nMemories added:")
print(result)




# Let us now see if mem0 remembers

search_result = mem_client.search(
    "what is my name and which technologies do i use ?",
    filters={
        "user_id" : "purnesh"
    }
)


print("\n Retrieved Memories")


for item in search_result["results"]:
    print(item["memory"])