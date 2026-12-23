import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource(show_spinner="Loading ShopEasy's documents...")
def load_resources():
    index = faiss.read_index(config.INDEX_PATH)
    with open(config.CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    model = SentenceTransformer(config.EMBEDDING_MODEL)
    return index, chunks, model


def search(question):
    """Return the closest chunks that score at least MIN_SCORE."""
    index, chunks, model = load_resources()
    query = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(query, config.TOP_K)

    return [
        {**chunks[i], "score": float(score)}
        for score, i in zip(scores[0], ids[0])
        if i != -1 and score >= config.MIN_SCORE
    ]
