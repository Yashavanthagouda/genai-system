from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
 
model = SentenceTransformer("all-MiniLM-L6-v2")
 
class EmbeddingService:
    def __init__(self):
        self.index = None
        self.texts = []
 
    def create_embeddings(self, chunks):
        embeddings = model.encode(chunks)
 
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))
 
        self.texts = chunks
 
    def search(self, query, k=5):
        query_embedding = model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding), k)
 
        results = []
        for idx in indices[0]:
            if idx < len(self.texts):
                results.append(self.texts[idx])
 
        return results
 