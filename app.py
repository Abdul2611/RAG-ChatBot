from sentence_transformers import SentenceTransformer
import numpy as np

print("RUNNING...")

# Dummy documents
documents = [
    {"page_content": "Airbnb allows users to rent homes."},
    {"page_content": "Business model is commission based."},
    {"page_content": "Target market is travelers worldwide."}
]

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Convert docs to embeddings
texts = [doc["page_content"] for doc in documents]
doc_embeddings = model.encode(texts)

# 🔥 USER QUESTION
query = input("\nAsk a question: ")

# Convert question to embedding
query_embedding = model.encode(query)

# Compute similarity
scores = np.dot(doc_embeddings, query_embedding)

# Get best match
best_index = np.argmax(scores)

print("\nMost relevant answer:")
print(texts[best_index])