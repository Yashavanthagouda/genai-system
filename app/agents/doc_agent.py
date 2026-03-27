def generate_summary(chunks):
    total = len(chunks)
 
    return {
        "summary": f"Project contains {total} logical code units (functions/classes)",
        "details": "System analyzed project structure, extracted meaningful code blocks, and prepared embeddings for intelligent search",
        "quality": "Intermediate analysis completed"
    }