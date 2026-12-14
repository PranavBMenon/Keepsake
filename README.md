# Keepsake 

Keepsake is a local AI-powered photo search engine that lets you find photographs using natural-language descriptions instead of manually browsing through folders.

Keepsake is built using OpenAi's CLIP model which turns your images into a numerical tesor embedding which is then stored in a file when you search for a file the natural language in which you search for it is also turned to a numerical tensor embedding which is then used to search what all other embeddings are near it by using Metas FAISS which is a library that helps us to determine the angle between 2 numerical emeddings

The goal of this project is simple it is to give a google photos like experience to the user though all their sensitive photos stay in their device itself.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| PyTorch | Deep learning inference |
| OpenCLIP | Image and text embeddings |
| FAISS | Efficient vector similarity search |
| Scikit-learn | PCA-based dimensionality reduction |
| Matplotlib | 3D embedding visualisation |
| NumPy | Numerical operations |
| Pillow | Image loading and preprocessing |
| SQLite | Image metadata and ID mapping |
| CTkinter | Desktop user interface |



## Architecture

```text
                  IMAGE LIBRARIES
                        |
                        v
               Image Loading (Pillow)
                        |
                        v
                Image Preprocessing
                        |
                        v
                  OpenCLIP Model
                    (ViT-B-32)
                        |
                        v
                 Image Embeddings
                        |
              +---------+---------+
              |                   |
              v                   v
         FAISS Index          SQLite DB
       (Image Vectors)      (Image Metadata)
              |                   |
              +---------+---------+
                        |
                  Persistent Storage


              TEXT SEARCH QUERY
                        |
                        v
                 Text Tokenizer
                        |
                        v
                  OpenCLIP Model
                        |
                        v
                  Text Embedding
                        |
                        v
                 FAISS Similarity
                     Search
                        |
                        v
                  Retrieved IDs
                        |
                        v
                 SQLite Lookup
                        |
                        v
                 Original Image Paths
                        |
                        v
                   Image Gallery
```

## How It Works

Keepsake uses a vision-language model to convert photographs and text queries into vectors in a shared embedding space.

1. Photographs are loaded and transformed into the format expected by CLIP.
2. OpenCLIP generates a numerical representation of each image.
3. The embeddings are normalized and stored in a FAISS index.
4. A natural-language search query is converted into an embedding using CLIP's text encoder.
5. FAISS compares the query vector against indexed image vectors and retrieves the closest matches.
6. SQLite maps the returned IDs to their corresponding image paths.

This allows queries such as "a dog sitting on a UFO" to retrieve relevant photographs without requiring those exact words to appear in a filename or description.

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/pranavbmenon/Keepsake.git
cd Keepsake
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Keepsake

```bash
python main.py
```

On the first launch, Keepsake downloads the pretrained OpenCLIP ViT-B-32 model weights. An internet connection is required for the initial download.

## Privacy

Keepsake is designed around local processing. Image embeddings, indexes and metadata are stored locally rather than requiring a cloud-based image search service.


## Screenshots

### Main Interface
The Keepsake desktop interface, featuring the library sidebar and search bar

![Main Interface](Images/1.jpg)

### Search Results
Retrieving visually relevant images based on semantic similarity.

![Search Results](Images/2.jpg)

### Visualize Feature
Plots the embeddings of your images in a 3D graph

![Search Results](Images/3.jpg)

## Future Prospects

Keepsake is an ongoing project, and its current implementation is just the starting point. I intend to continue developing it by introducing new features, improving existing functionality, refining the user experience, and addressing bugs as they arise.

Keepsake is actively being developed. I plan to continue working on the project, adding features, polishing existing functionality, improving performance, fixing bugs, and incorporating feedback.

This repository will evolve as development progresses, so expect changes, improvements, and new features over time.

## AI Disclosure

I used AI mainly as a learning tool throughout the development of Keepsake. It helped me go through documentation, understand unfamiliar libraries and concepts, explore different approaches, and troubleshoot issues. Most of my use was centred around understanding how things work and figuring out how to implement them myself, rather than having AI write the code for me.I have also used AI for the implementation of the Visualize feature.

## Important

1. The folder which you use as a Library should only contain image files no other folders or files should be in it
2. On startup, Keepsake may take a while to load (up to a few minutes on some machines) because it has to load several large libraries. Performance improvements are planned for the future.


## Additional Info
I have also added the files of my first try at this with florence without using numericala embeddings and also the file which contains just the backend code in it title (CLIP.py,Search.py)

Ive also added a visualize feature for fun it lets the user see their numerical embeddings in a 3D visual plot

---
