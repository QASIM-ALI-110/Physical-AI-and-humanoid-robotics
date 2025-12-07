import os
from dotenv import load_dotenv
import qdrant_client
import google.generativeai as genai
from langchain.text_splitter import RecursiveCharacterTextSplitter
from pathlib import Path

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

COLLECTION_NAME = "textbook_knowledge"
DOCS_DIR = Path("../docs-web/docs") # Relative path to the Docusaurus docs directory

class GeminiEmbeddings:
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        model = genai.GenerativeModel('embedding-001')
        return [model.embed_content(content=text)['embedding'] for text in texts]

def get_documents_from_docs_web(docs_dir: Path):
    documents = []
    for chapter_dir in docs_dir.iterdir():
        if chapter_dir.is_dir() and chapter_dir.name.startswith("01-module-1-ros2"): # Only process Module 1 for now
            chapter_title = chapter_dir.name.replace("01-module-1-ros2", "Module 1: ROS 2").replace("-", " ").title()
            for md_file in chapter_dir.glob("*.md"):
                with open(md_file, "r", encoding="utf-8") as f:
                    content = f.read()

                # Derive URL from file path relative to docs-web/docs
                relative_path = md_file.relative_to(docs_dir.parent.parent)
                url = f"/{relative_path.as_posix()}" # Docusaurus URLs often mirror file paths

                documents.append({
                    "page_content": content,
                    "chapter": chapter_title,
                    "url": url
                })
    return documents

def chunk_documents(documents: list[dict]):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        is_separator_regex=False,
    )
    chunks = []
    for doc in documents:
        content_chunks = text_splitter.split_text(doc["page_content"])
        for chunk in content_chunks:
            chunks.append({
                "page_content": chunk,
                "chapter": doc["chapter"],
                "url": doc["url"]
            })
    return chunks

def upsert_to_qdrant(chunks: list[dict], embeddings_generator: GeminiEmbeddings):
    client = qdrant_client.QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

    # Ensure the collection exists
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=qdrant_client.models.VectorParams(size=768, distance=qdrant_client.models.Distance.COSINE),
    )

    # Generate embeddings and prepare points for upsert
    texts = [chunk["page_content"] for chunk in chunks]
    embeddings = embeddings_generator.embed_documents(texts)

    points = []
    for i, chunk in enumerate(chunks):
        points.append(
            qdrant_client.models.PointStruct(
                id=i, # Simple incremental ID for now
                vector=embeddings[i],
                payload=chunk,
            )
        )

    # Upsert points in batches
    batch_size = 100
    for i in range(0, len(points), batch_size):
        batch = points[i:i + batch_size]
        client.upsert(
            collection_name=COLLECTION_NAME,
            wait=True,
            points=batch,
        )
        print(f"Upserted {len(batch)} points.")

    print(f"Successfully upserted {len(points)} documents to Qdrant collection '{COLLECTION_NAME}'")

def main():
    if not GEMINI_API_KEY or not QDRANT_URL or not QDRANT_API_KEY:
        print("Error: Please set GEMINI_API_KEY, QDRANT_URL, and QDRANT_API_KEY environment variables.")
        return

    print(f"Processing documents from: {DOCS_DIR.resolve()}")
    documents = get_documents_from_docs_web(DOCS_DIR)
    print(f"Found {len(documents)} raw documents.")

    chunks = chunk_documents(documents)
    print(f"Generated {len(chunks)} chunks.")

    embeddings_generator = GeminiEmbeddings()
    upsert_to_qdrant(chunks, embeddings_generator)

if __name__ == "__main__":
    main()