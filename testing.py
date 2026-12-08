import faiss
import numpy as np
index=faiss.read_index("images.faiss")
query = np.random.rand(1, 512).astype("float32")
faiss.normalize_L2(query)
scores, ids = index.search(query, 3)
print(scores,ids)