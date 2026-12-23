import streamlit as st

import llm
import rag

st.set_page_config(page_title="ShopEasy Support Bot", page_icon="🛒")
st.title("🛒 ShopEasy Support Bot")
st.caption("Ask about returns, delivery, payments, warranty or your account.")


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            names = ", ".join(
                s.replace(".pdf", "").replace("_", " ") for s in message["sources"]
            )
            st.caption(f"Source: {names or 'no matching document'}")


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question", max_chars=500)

if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    try:
        with st.spinner("Checking our policies..."):
            text, sources = llm.answer(question, rag.search(question))
    except Exception as error:
        print("ERROR:", repr(error))   # appears in the Streamlit Cloud logs
        st.error(f"Sorry, something went wrong ({type(error)._name_}). Please try again.")
    else:
        reply = {"role": "assistant", "content": text, "sources": sources}
        st.session_state.messages.append(reply)
        show(reply)
