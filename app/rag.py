# 7. RAG
import os
import chromadb
from google import genai
from app import config as C
from app.logic import ROOT

def _embed(texts):
    client = genai.Client(api_key=os.environ['GOOGLE_API_KEY'])
    return [e.values for e in client.models.embed_content(model=C.EMBED_MODEL, contents=texts).embeddings]

def _collection():
    col = chromadb.PersistentClient(str(ROOT / 'vector_store')).get_or_create_collection(
        'kababjees', metadata={'hnsw:space': 'cosine'})
    if col.count() == 0:
        kb = ROOT / 'knowledge_base'
        docs = (kb / 'extracted_menu.txt').read_text().split('\f')
        docs += (kb / 'restaurant_policies.txt').read_text().split('\n\n')
        docs = [d.strip() for d in docs if d.strip()]
        col.add(ids=[str(i) for i in range(len(docs))], documents=docs, embeddings=_embed(docs))
    return col

def retrieve(question, k=4):
    col = _collection()
    return col.query(query_embeddings=_embed([question]), n_results=k)['documents'][0]
