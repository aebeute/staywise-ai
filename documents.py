from pathlib import Path


def load_documents():
    folder = Path(__file__).parent / "documents"
    documents = []

    for file in sorted(folder.glob("*.txt")):
        documents.append({
            "name": file.name,
            "text": file.read_text(encoding="utf-8")
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    assert len(documents) == 7
    assert all(doc["text"].strip() for doc in documents)

    print(f"Successfully loaded {len(documents)} documents.")
    print("Both checks passed!")