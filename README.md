# Keepsake 

Keepsake is a local AI-powered photo search engine that lets you find photographs using natural-language descriptions instead of manually browsing through folders which is very slow and teadious.

Keepsake is built using OpenAi's CLIP model which turns your images into a numerical tesor embedding which is then stored in a file when you search for a file the natural language in which you search for it is also turned to a numerical tensor embedding which is then used to search what all other embeddings are near it by using Metas FAISS which is a library that helps us to determine the angle between 2 numerical emeddings

The goal of this project is simple it is to give a google photos like experience to the user though all their sensitive photos stay in their device itself.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| PyTorch | Deep learning |
| OpenCLIP | Image and text embeddings |
| FAISS | vector similarity search |
| Scikit-learn | dimensionality reduction |
| Matplotlib | 3D visualisation |
| NumPy | Numerical operations |
| Pillow | Image loading and preprocessing |
| SQLite | Database |
| CTkinter | Desktop user interface |


## Architecture

```text
Image Library -> Preprocessing -> OpenCLIP -> Image Embeddings -> FAISS Index
                                                            |
                                                            └> SQLite Database

Text Query -> OpenCLIP -> Text Embedding -> FAISS Search -> SQLite Lookup -> Image Gallery
```
## How It Works

Keepsake uses a vision-language model to convert photographs and text queries into vectors.

1. Photographs are loaded and transformed into the format expected by CLIP.
2. OpenCLIP generates a numerical representation of each image.
3. The embeddings are normalized and stored in a FAISS index.
4. A natural-language search query is converted into an embedding using CLIP's text encoder.
5. FAISS compares the query vector against indexed image vectors and retrieves the closest matches.
6. SQLite maps the returned IDs to their corresponding image paths.

This allows queries such as "a dog sitting on a UFO and eating a banana" to retrieve relevant photographs without requiring those exact words to appear in a filename or description.

## Installation

### Download (Windows)

Download the latest `.exe` file from the [Releases](https://github.com/pranavbmenon/Keepsake/releases) section and run it to launch Keepsake.

### Run from Source

```bash
git clone https://github.com/pranavbmenon/Keepsake.git
cd Keepsake
pip install -r requirements.txt
python main.py
```

On the first launch, Keepsake downloads the pretrained OpenCLIP ViT-B-32 model weights. An internet connection is required for the initial download.

## Privacy

keepsake completely runs offline and dosent send your images to any cloud service or provider.

## Screenshots

### Main Interface

![Main Interface](Images/1.jpg)

### Search Results

![Search Results](Images/2.jpg)

### Visualize Feature

![Search Results](Images/3.jpg)

## Future Prospects

keepsake will continue to be delveloped in the future, im also planning to add several other features like grouping people by their faces,support for videos,and much more

## AI Disclosure

I used AI mainly as a learning tool throughout the development of Keepsake. It helped me go through documentation and understand unfamiliar libraries and concepts. Most of my use was around understanding how things work and figuring out how to implement them myself, rather than having AI write the code for me.I have also used AI for the implementation of the Visualize feature.

## Important

1. The folder which you use as a Library should only contain image files no other folders or files should be in it
2. On startup, Keepsake may take a while to load (up to a few minutes on some machines) because it has to load several large libraries. Performance improvements are planned for the future.
3. keepsake is only designed for usage in windows operating sysetem
4. Do not delete or modify you library while the app is running if you so just close and relaunch the app for them to be in sync


## Additional Info

I have also added the files of my first try at this with florence without using numericala embeddings and also the file which contains just the backend code in it title (CLIP.py,Search.py)

Ive also added a visualize feature for fun it lets the user see their numerical embeddings in a 3D visual plot

Also do report bugs and problems ill be happpy to solve them

---
