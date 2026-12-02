import os
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


CHROMA_DIR = "vector_db"
COLLECTION_NAME = "meeting_transcript"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

def get_embed():
  return HuggingFaceEmbeddings(
    model_name = EMBEDDING_MODEL,
   model_kwargs = {'device': 'cpu'},
  )

def build_vecStore(transcript : str) -> Chroma:
    print("building vectore store")

    splitter = RecursiveCharacterTextSplitter(
       chunk_size = 500,
       chunk_overlap = 50,
    )
    chunks = splitter.split_text(transcript)

    docs = [
       Document(page_content= chunk , metadata = {'chunk_index' : i})
       for i , chunk in enumerate(chunks)
    ]

    embedding = get_embed()
    vector_store = Chroma.from_documents(
       documents= docs,
       embedding= embedding,
       collection_name= COLLECTION_NAME,
       persist_directory= CHROMA_DIR
    )
    return vector_store


def load_vector() -> Chroma:
   embedding = get_embed()
   vector_store = Chroma(
      collection_name= COLLECTION_NAME,
      embedding_function= embedding,
      persist_directory= CHROMA_DIR
   )
   return vector_store
    
def get_retrivers(vectore_store : Chroma , k : int = 3):
   return vectore_store.as_retriever(
      search_type = 'similarity',
      search_kwargs = {"k" : k}
   )






