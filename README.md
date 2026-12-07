# Keepsake 📸

**Your memories, searchable with AI.**

Keepsake is a local AI-powered photo search engine that helps you find photographs using natural-language descriptions instead of manually browsing through folders.

It uses a vision-language model to analyse images, generate descriptions, and extract searchable metadata. This information is stored locally, making subsequent searches fast and efficient.

## ✨ Features

- **AI Image Descriptions:** Generate descriptions and tags using Florence-2.
- **Natural Language Search:** Find images by describing their contents, surroundings, or activities.
- **People Tagging:** Manually associate people with photographs.
- **OCR Search:** Search for text appearing in images and screenshots.
- **Local Processing:** Process and store images locally without cloud uploads.
- **Image Optimization:** Resize images before inference to reduce memory usage.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Florence-2 | Image understanding and captioning |
| Pillow | Image preprocessing |
| SQLite | Metadata storage |
| SQLite FTS5 | Full-text search |
| Streamlit | User interface |

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Keepsake
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 🔍 How It Works

1. Import photographs into Keepsake.
2. Florence-2 analyses each image and generates descriptions.
3. Descriptions and metadata are stored in an SQLite database.
4. Users enter text-based queries to find matching photographs.
5. Keepsake searches the stored metadata and displays relevant images.

## 🔒 Privacy

Keepsake is designed around local processing. Photographs and their associated metadata stay on your machine.

## 🚧 Project Status

Currently under development. Features and implementation may evolve as the project grows.

---

*Remember your photographs. Find them with Keepsake.*