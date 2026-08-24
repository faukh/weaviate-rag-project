
import os
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

from src.embeddings import get_embedding_model
from src.weaviate_store import connect_weaviate, get_collection
from src.rag_pipeline import ask_weaviate_rag


# 1. Read credentials from environment variables
weaviate_url = os.environ["WEAVIATE_URL"]
weaviate_api_key = os.environ["WEAVIATE_API_KEY"]


# 2. Connect to Weaviate Cloud
client = connect_weaviate(
    weaviate_url,
    weaviate_api_key
)


# 3. Get existing Weaviate collection
collection = get_collection(
    client,
    "RAGDocuments"
)


# 4. Load embedding model
embedding_model = get_embedding_model()


# 5. Load free LLM
model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


# 6. Ask a question
question = "What is FAISS?"

answer = ask_weaviate_rag(
    question,
    collection,
    embedding_model,
    tokenizer,
    model
)


# 7. Print result
print("Question:", question)
print("Answer:", answer)


# 8. Close Weaviate connection
client.close()
