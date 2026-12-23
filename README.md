# ShopEasy Support Bot

A RAG chatbot that answers customer questions only from ShopEasy's policy
documents and shows the source.

Flow: Question -> FAISS search -> top chunks -> Groq -> answer + source

## Run locally

    pip install -r requirements.txt
    # create .streamlit/secrets.toml containing: GROQ_API_KEY = "your key"
    streamlit run app.py

## Deploy

Deploy on Streamlit Community Cloud with app.py as the main file and
GROQ_API_KEY added under Secrets.

## Notes

- Customers can only ask questions. There are no uploads.
- Each question is answered on its own, without chat memory.
- Staff-only documents are never indexed.
- Rebuild vector_store in Colab when a policy changes.
