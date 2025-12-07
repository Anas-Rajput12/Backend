import cohere
from qdrant_client import QdrantClient

# Initialize Cohere client
cohere_client = cohere.Client("pvfJyVoaE0lbMZ8zV7cq4tcp7RkU3i5EjMNGeJg0")
EMBED_MODEL = "embed-english-v3.0"

# Connect to Qdrant Cloud
qdrant_client = QdrantClient(
    url="https://44b695dd-2a14-4fcc-8678-252a0c4e3ce4.us-east4-0.gcp.cloud.qdrant.io:6333", 
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.EQFZ8kvc70PlcTw-Ct4knYJa9SrnSwtUH0ukCccmDk8",
)

def get_embedding(text):
    """Get embedding vector from Cohere Embed v3"""
    response = cohere_client.embed(
        model="embed-english-v3.0",
        input_type="search_query",  # Use search_query for queries
        texts=[text],
    )
    return response.embeddings[0]  # Return the first embedding

def retrieve(query):
    embedding = get_embedding(query)
    result = qdrant_client.query_points(
        collection_name="physical_ai_book",
        query=embedding,
        limit=5
    )
    return [point.payload["text"] for point in result.points]

# Test
print(retrieve("What data do you have?"))
