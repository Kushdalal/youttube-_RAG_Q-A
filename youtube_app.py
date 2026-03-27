import streamlit as st
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain
from langchain_core.documents import Document  # ✅ NEW

# ------------------ CONFIG ------------------
st.set_page_config(page_title="YouTube RAG App", layout="wide")
st.title("🎥 YouTube Video Q&A (RAG)")

# Load API key
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("google_api_key")

# ------------------ INPUT ------------------
youtube_url = st.text_input("Enter YouTube URL:")
question = st.text_input("Ask a question about the video:")

# ------------------ BUTTON ------------------
if st.button("Get Answer"):

    if not youtube_url or not question:
        st.warning("Please enter both YouTube URL and question")

    else:
        with st.spinner("Processing..."):

            # Load transcript
            loader = YoutubeLoader.from_youtube_url(
                youtube_url,
                language=['en', 'hi']
            )
            docs = loader.load()

            # ✅ FIXED: Proper timestamp-aware splitting
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=400,
                chunk_overlap=50
            )

            new_docs = []

            for doc in docs:
                start = doc.metadata.get("start", 0)

                splits = text_splitter.split_text(doc.page_content)

                for chunk in splits:
                    minutes = int(start // 60)
                    seconds = int(start % 60)

                    new_doc = Document(
                        page_content=chunk,
                        metadata={
                            "start": start,
                            "timestamp": f"{minutes:02d}:{seconds:02d}"
                        }
                    )

                    new_docs.append(new_doc)

            documents = new_docs  # ✅ use fixed docs

            # Embeddings
            embedding = GoogleGenerativeAIEmbeddings(
                model="gemini-embedding-001"
            )

            # Vector store
            db = FAISS.from_documents(documents, embedding)

            # Retriever
            retriever = db.as_retriever(search_kwargs={"k": 4})

            # LLM
            llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                temperature=0.2
            )

            # Prompt
            prompt = ChatPromptTemplate.from_template("""
You are a strict RAG assistant.

Follow these rules strictly:
- Answer ONLY using the given context
- Do NOT hallucinate
- If answer not found, say: "The answer is not available in the context"

Return response in this format:

Answer:
<your answer>

Timestamps:
<list all relevant timestamps like [00:10], [01:25]>

Context:
{context}

Question:
{input}
""")

            # Chains
            document_chain = create_stuff_documents_chain(llm, prompt)
            retrieval_chain = create_retrieval_chain(retriever, document_chain)

            # Response
            response = retrieval_chain.invoke({"input": question})

        # ------------------ OUTPUT ------------------
        st.subheader("📌 Answer:")
        st.write(response["answer"])

        