# Keepsake 📸

**Your memories, searchable with AI.**

Keepsake is a local AI-powered photo search engine that lets you find photographs using natural-language descriptions instead of manually browsing through folders.

Keepsake is built using OpenAi's CLIP model which turns your images into a numerical tesor embedding which is then stored in a file when you search for a file the natural language in which you search for it is also turned to a numerical tensor embedding which is then used to search what all other embeddings are near it by using Metas FAISS which is a library that helps us to determine the angle between 2 numerical emeddings

The goal of this project is simple it is to give a google photos like experience to the user though all their sensitive photos stay in their device itself.

## ✨ Features

- **Semantic Image Search:** Find photographs using natural-language queries.
- **CLIP Embeddings:** Represent images and text in a shared vector space using OpenCLIP.
- **Similarity Search:** Retrieve relevant photographs using FAISS and cosine similarity.
- **Local Indexing:** Generate and store image embeddings locally.
- **Metadata Storage:** Use SQLite to maintain image paths and their corresponding index IDs.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| PyTorch | Deep learning inference |
| OpenCLIP | Image and text embeddings |
| FAISS | Efficient vector similarity search |
| NumPy | Numerical operations |
| Pillow | Image loading and preprocessing |
| SQLite | Image metadata and ID mapping |
| CTkinter | Desktop user interface |

## 🔍 How It Works

Keepsake uses a vision-language model to convert photographs and text queries into vectors in a shared embedding space.

1. **Image preprocessing:** Photographs are loaded and transformed into the format expected by CLIP.
2. **Embedding generation:** OpenCLIP generates a numerical representation of each image.
3. **Vector indexing:** The embeddings are normalized and stored in a FAISS index.
4. **Query encoding:** A natural-language search query is converted into an embedding using CLIP's text encoder.
5. **Similarity search:** FAISS compares the query vector against indexed image vectors and retrieves the closest matches.
6. **Image retrieval:** SQLite maps the returned IDs to their corresponding image paths.

This allows queries such as "a dog sitting on a sofa" to retrieve relevant photographs without requiring those exact words to appear in a filename or description.

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Keepsake
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

> The application and its desktop interface are currently under development. Setup and execution instructions will be expanded as the project structure stabilizes.

## 🔒 Privacy

Keepsake is designed around local processing. Image embeddings, indexes and metadata are stored locally rather than requiring a cloud-based image search service.

## 🚧 Roadmap

- [x] CLIP-based image embedding generation
- [x] Text-to-image semantic search
- [x] FAISS vector indexing
- [x] SQLite image ID mapping
- [ ] PySide6 desktop interface
- [ ] Interactive photo gallery
- [ ] Image previews and browsing
- [ ] Incremental image indexing
- [ ] People tagging
- [ ] OCR-based search

## 📌 Project Status

Keepsake is currently an experimental project under active development. Its semantic search pipeline is functional, while the desktop application and additional photo-management features are still being developed.

---

*Remember your photographs. Find them with Keepsake.*