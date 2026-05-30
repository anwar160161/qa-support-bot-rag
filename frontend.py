import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/ask"


st.set_page_config(
    page_title="AWS Lambda RAG Bot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AWS Lambda RAG Assistant")

st.caption(
    "Retrieval Augmented Generation (RAG) powered by FastAPI, FAISS, Sentence Transformers and Gemini"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if (
            message["role"] == "assistant"
            and "sources" in message
        ):

            with st.expander("📚 Sources"):

                for source in message["sources"]:
                    st.markdown(
                        f"- [{source}]({source})"
                    )


# Chat Input
prompt = st.chat_input(
    "Ask me anything about AWS Lambda..."
)


if prompt:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner(
            "Searching AWS Lambda documentation..."
        ):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": prompt
                    },
                    timeout=180
                )

                response.raise_for_status()

                data = response.json()

                answer = data["answer"]

                sources = data["sources"]

                st.markdown(answer)

                with st.expander(
                    "📚 Sources"
                ):

                    for source in sources:
                        st.markdown(
                            f"- [{source}]({source})"
                        )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    }
                )

            except Exception as e:

                error_message = (
                    f"Error: {str(e)}"
                )

                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message
                    }
                )


# Sidebar
with st.sidebar:

    st.header("About")

    st.markdown(
        """
        ### AWS Lambda RAG Bot

        Features:

        - Retrieval Augmented Generation (RAG)
        - Semantic Search
        - AWS Lambda Knowledge Base
        """
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()