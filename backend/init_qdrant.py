from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

client = QdrantClient(host="localhost", port=6333)


def init_vectors() -> None:
    # Collection cho xu hướng viral (Hybrid search: Ý nghĩa + Chỉ số)
    client.recreate_collection(
        collection_name="viral_trends",
        vectors_config={
            "semantic": VectorParams(size=1024, distance=Distance.COSINE),
            "performance": VectorParams(size=32, distance=Distance.EUCLID),
        },
    )
    # Collection cho ngữ nghĩa Hashtag
    client.recreate_collection(
        collection_name="hashtag_semantics",
        vectors_config=VectorParams(size=1024, distance=Distance.COSINE),
    )
    print("✅ Qdrant Collections Initialized!")


if __name__ == "__main__":
    init_vectors()
