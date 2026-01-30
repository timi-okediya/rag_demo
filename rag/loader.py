from llama_index.core import SimpleDirectoryReader, Document
from config import DOCS_DIR
from bs4 import BeautifulSoup
import os

def clean_django_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    for cls in ["related", "breadcrumb", "toc", "sidebar"]:
        for tag in soup.select(f".{cls}"):
            tag.decompose()

    lines = []
    for tag in soup.find_all(["h1", "h2", "h3", "p", "pre", "li"]):
        text = tag.get_text(" ", strip=True)
        if text:
            if tag.name in ["h1", "h2", "h3"]:
                lines.append(f"\n## {text}\n")
            else:
                lines.append(text)

    return "\n".join(lines)


def load_documents():
    """
    Load documentation files and CLEAN HTML content.
    """
    raw_docs = SimpleDirectoryReader(
        DOCS_DIR,
        recursive=True,
        required_exts=[".html"],
    ).load_data()


    cleaned_docs = []

    for doc in raw_docs:
        text = doc.text

        # Only clean HTML files
        if doc.metadata.get("file_path", "").endswith(".html"):
            text = clean_django_html(text)

        cleaned_docs.append(
            Document(
                text=text,
                metadata=doc.metadata
            )
        )

    return cleaned_docs