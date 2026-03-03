
import sys, glob, os
from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredMarkdownLoader, UnstructuredHTMLLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from src.retrievers.vectorstore import get_vectorstore

def load_path(path):
    docs = []
    for p in glob.glob(os.path.join(path, "**/*"), recursive=True):
        pl = p.lower()
        try:
            if pl.endswith(".pdf"):
                docs.extend(PyPDFLoader(p).load())
            elif pl.endswith(".md"):
                docs.extend(UnstructuredMarkdownLoader(p).load())
            elif pl.endswith(('.html', '.htm')):
                docs.extend(UnstructuredHTMLLoader(p).load())
            elif pl.endswith('.txt'):
                docs.extend(TextLoader(p, encoding="utf-8").load())
        except Exception as e:
            print(f"Skip {p}: {e}")
    return docs

def chunk(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    return splitter.split_documents(docs)

def main(folder):
    vs = get_vectorstore()
    docs = load_path(folder)
    chunks = chunk(docs)
    if chunks:
        vs.add_documents(chunks)
    print(f"Ingested {len(chunks)} chunks into Pinecone.")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "./sample_docs")
