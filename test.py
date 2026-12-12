import os
import faiss

if not os.path.exists("images.faiss"):
    print("images.faiss not found")
else:
    index = faiss.read_index("images.faiss")
    print(f"Total vectors in FAISS: {index.ntotal}")