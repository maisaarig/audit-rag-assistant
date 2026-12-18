import os
import json
import time

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

DATA_DIR = "data"
CHUNKS_FILE = "chunks.json"          # cache: avoids re-reading the PDFs
STORE_FILE = "vector_store.json"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
BATCH_SIZE = 32                      


#Load the PDFs
try:
    import pymupdf

    def read_pdf(path):
        with pymupdf.open(path) as doc:
            return [page.get_text() for page in doc]
    READER = "PyMuPDF"
except Exception:
    from pypdf import PdfReader

    def read_pdf(path):
        return [page.extract_text() or "" for page in PdfReader(path).pages]
    READER = "pypdf"


def load_pdfs():
    docs = []
    pdfs = sorted(f for f in os.listdir(DATA_DIR) if f.lower().endswith(".pdf"))
    print(f"{len(pdfs)} PDF trouvés (lecture avec {READER})")
    for i, name in enumerate(pdfs, 1):
        start = time.time()
        pages = read_pdf(os.path.join(DATA_DIR, name))
        for page_num, text in enumerate(pages):
            if text.strip():
                docs.append(Document(page_content=text,
                                     metadata={"source": name, "page": page_num}))
        print(f"  [{i}/{len(pdfs)}] {name} : {len(pages)} pages ({time.time() - start:.1f} s)")
    return docs


#Split into chunks or reload
if os.path.exists(CHUNKS_FILE):
    with open(CHUNKS_FILE, encoding="utf-8") as f:
        chunks = [Document(page_content=c["text"], metadata=c["metadata"]) for c in json.load(f)]
    print(f"{len(chunks)} chunks rechargés depuis {CHUNKS_FILE} (PDF non relus)")
else:
    docs = load_pdfs()
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    with open(CHUNKS_FILE, "w", encoding="utf-8") as f:
        json.dump([{"text": c.page_content, "metadata": c.metadata} for c in chunks],
                  f, ensure_ascii=False)
    print(f"{len(docs)} pages -> {len(chunks)} chunks, sauvegardés dans {CHUNKS_FILE}")


# Embeddings in batches + save
emb = OllamaEmbeddings(model="bge-m3")
store = InMemoryVectorStore(emb)

n_batches = (len(chunks) + BATCH_SIZE - 1) // BATCH_SIZE
start = time.time()
for b in range(n_batches):
    batch = chunks[b * BATCH_SIZE:(b + 1) * BATCH_SIZE]
    store.add_documents(batch)
    print(f"  embeddings : lot {b + 1}/{n_batches} ({time.time() - start:.0f} s)")

store.dump(STORE_FILE)
print(f"Terminé : {len(chunks)} chunks indexés dans {STORE_FILE} en {time.time() - start:.0f} s")