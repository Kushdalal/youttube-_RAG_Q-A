# YouTube Video Question Answering (RAG) App

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) based application built using Streamlit and LangChain. It allows users to input a YouTube video URL and ask questions about the video content.

The application extracts the transcript from the video, processes it into smaller chunks, stores it in a vector database (FAISS), and retrieves relevant context to generate accurate answers using Google Gemini.

---

## Features
- Accepts YouTube video URLs
- Extracts video transcripts automatically
- Supports multiple languages (English and Hindi)
- Uses semantic search for relevant context
- Provides timestamp-based answers
- Ensures answers are strictly based on retrieved context
- Simple and interactive Streamlit interface

---

## Tech Stack
- Python
- Streamlit
- LangChain
- Google Gemini (Generative AI)
- FAISS (Vector Database)
- YouTube Transcript Loader

---

## Project Structure
```
project/
├── youtube_app.py      # Main Streamlit application
├── .env               # API key configuration
└── README.md          # Documentation
```

---

## Installation

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd project-folder
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install streamlit langchain langchain-community langchain-google-genai faiss-cpu python-dotenv
```

---

## Environment Setup

Create a `.env` file and add:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
streamlit run youtube_app.py
```

---

## How to Use

1. Enter a YouTube video URL
2. Enter your question related to the video
3. Click "Get Answer"
4. The app will:
   - Retrieve relevant transcript segments
   - Generate an answer based only on context
   - Provide timestamps for reference

---

## Output Format

The application returns responses in the following format:

Answer:
<generated answer>

Timestamps:
<relevant timestamps>

---

## Notes
- Answers are strictly based on retrieved transcript context
- If no answer is found, the system will respond accordingly
- Requires internet connection for transcript extraction
- Ensure a valid API key is provided

---

## Use Cases
- Video content summarization
- Learning from educational videos
- Quick information extraction from long videos
- Research and analysis

---

## License
This project is for educational purposes only.

---

## Author
Kush