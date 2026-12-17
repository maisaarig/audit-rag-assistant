from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import Ollama_Embeddings
from langchain_core.vectorstore import InMemoryVectorStore

folder = 'data/'
files = PyPDFDirectoryLoader(folder).load()

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
chunks = splitter.split_documents(files)  
#print(f"{len(files)} pages -> {len(chunks)} chunks")

emb = Ollama_Embeddings(model="bge-m3")
InMemoryVectorStore.from_documents(chunks, emb).dump("vector_store.json")





