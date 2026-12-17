from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

folder = 'data/'
files = PyPDFDirectoryLoader(folder).load()

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
chunks = splitter.split_documents(files)  
#print(f"{len(files)} pages -> {len(chunks)} chunks")

emb = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
Chroma.from_documents(chunks, emb, persist_directory="chroma_db")




