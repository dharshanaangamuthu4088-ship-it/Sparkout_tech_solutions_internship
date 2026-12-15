# DAY 14 – Retrieval-Augmented Generation (RAG) & Document Q&A Chatbot

## Project Overview

The **Document Q&A Chatbot** is an AI-powered application that answers user questions using information retrieved from uploaded documents.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate accurate, context-based responses using Google's Gemini API.

The chatbot supports TXT, Markdown and PDF documents. It also identifies source documents and responds with "Not found in the available documents." when the requested information is unavailable.

## Objectives

- Understand why LLMs need external knowledge sources.
- Implement the Retrieval-Augmented Generation workflow.
- Load and process TXT, Markdown and PDF documents.
- Split documents into smaller chunks with overlapping text.
- Understand keyword-based and semantic retrieval.
- Generate text embeddings using Sentence Transformers.
- Calculate cosine similarity between embeddings.
- Retrieve relevant document chunks.
- Generate grounded answers using Gemini.
- Integrate the RAG pipeline with FastAPI.
- Build a simple web-based chatbot interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Google Gemini API | Context-based answer generation |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| NumPy | Vector operations |
| Scikit-learn concepts | Similarity and retrieval concepts |
| Py