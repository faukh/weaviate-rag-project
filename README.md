
# Weaviate Cloud RAG Project

A Retrieval-Augmented Generation (RAG) project built with Weaviate Cloud, local Hugging Face embeddings, metadata-aware vector search, and a free FLAN-T5 language model.

## Project Flow

PDF  
→ Text Loading  
→ Chunking  
→ Embeddings in Google Colab  
→ Upload vectors + text + metadata to Weaviate Cloud  
→ Vector Search in Weaviate  
→ Retrieved Context  
→ FLAN-T5  
→ Final Answer

## What This Project Demonstrates

- Connecting Google Colab to Weaviate Cloud
- Using API authentication with a cluster URL and API key
- Creating a remote Weaviate collection
- Uploading vectors, text, and metadata
- Performing semantic vector search
- Using metadata filters
- Retrieving context from a remote vector database
- Generating final answers with a free Hugging Face LLM

## Technologies Used

- Python
- Google Colab
- Weaviate Cloud
- Weaviate Python Client
- Sentence Transformers
- LangChain document loaders / text splitters
- Hugging Face Transformers
- FLAN-T5

## Project Structure

```text
weaviate-rag-project/
├── data/
│   └── sample_rag_document.pdf
├── src/
│   ├── embeddings.py
│   ├── weaviate_store.py
│   └── rag_pipeline.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
