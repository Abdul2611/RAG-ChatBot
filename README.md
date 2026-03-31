# RAG-based Chatbot (Beginner AI Project)

## 🚀 Overview
This project demonstrates a basic Retrieval-Augmented Generation (RAG) system built using Python.

The chatbot retrieves relevant information from stored documents using embeddings and semantic similarity, then generates responses based on that context.

## 🧠 Features
- Document-based question answering
- Embeddings using SentenceTransformers
- Semantic search using vector similarity
- Simple chatbot interaction loop

## ⚙️ Tech Stack
- Python
- SentenceTransformers
- NumPy

## 📌 How it Works
1. Convert documents into embeddings
2. Convert user query into embedding
3. Find most similar document using cosine similarity
4. Return context-based answer

## ▶️ Run the Project
    bash
python app.py