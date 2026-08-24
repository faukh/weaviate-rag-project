
import weaviate
from weaviate.classes.init import Auth


def connect_weaviate(cluster_url, api_key):

    client = weaviate.connect_to_weaviate_cloud(
        cluster_url=cluster_url,
        auth_credentials=Auth.api_key(api_key)
    )

    return client


def get_collection(client, collection_name="RAGDocuments"):

    collection = client.collections.get(collection_name)

    return collection
