
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings, AzureOpenAIEmbeddings
from pinecone import Pinecone
from src.config import *

def _embeddings():
    if PROVIDER == "azure":
        return AzureOpenAIEmbeddings(model=EMBED_MODEL)
    return OpenAIEmbeddings(model=EMBED_MODEL)

def get_vectorstore():
    pc = Pinecone(api_key=PINECONE_API_KEY)
    index_name = PINECONE_INDEX
    embeddings = _embeddings()
    return PineconeVectorStore(index_name=index_name, embedding=embeddings)
