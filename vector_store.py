from fastembed import TextEmbedding
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

COLLECTION = "events"

# The first run downloads this small model (about 130 MB), so it takes a moment
model = TextEmbedding("BAAI/bge-small-en-v1.5")   # makes vectors of 384 numbers
client = QdrantClient(url="http://localhost:6333")          # stores data in a local folder


def setup():
    if not client.collection_exists(COLLECTION):
        client.create_collection(
            COLLECTION,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )


# def event_to_text(event):
#     # The sentence we turn into a vector
#     return (
#         "Order " + event["order_id"] + " from " + event["source"]
#         + " is " + event["status"] + ": " + event["message"]
#     )

def event_to_text(event):
    return event["status"] + ": " + event["message"]

def embed(text):
    return list(model.embed([text]))[0].tolist()


def store_vector(pg_id, event):
    client.upsert(
        COLLECTION,
        points=[
            PointStruct(
                id=pg_id,                      # same id as the PostgreSQL row
                vector=embed(event_to_text(event)),
                payload={
                    "order_id": event["order_id"],
                    "source": event["source"],
                    "status": event["status"],
                    "message": event["message"],
                    "event_time": event["timestamp"],
                },
            )
        ],
    )


def search(question, limit=3):
    result = client.query_points(COLLECTION, query=embed(question), limit=limit)
    return result.points

def close():
    client.close()