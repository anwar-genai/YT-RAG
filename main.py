# YT-RAG/main.py
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# 🔁 LangChain v0.2 imports
from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA

app = FastAPI(title="YT-RAG")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Query(BaseModel):
    url: str
    question: str

@app.get("/", response_class=HTMLResponse)
def root():
    return "<h1>YT-RAG is running 🚀</h1><p>POST to <code>/ask</code></p>"

@app.post("/ask")
def ask(query: Query):
    loader = YoutubeLoader.from_youtube_url(
        query.url, language=["en"], add_video_info=True
    )
    docs = loader.load()
    splits = RecursiveCharacterTextSplitter(
        chunk_size=500, chunk_overlap=50
    ).split_documents(docs)
    vectordb = Chroma.from_documents(splits, OpenAIEmbeddings())
    qa = RetrievalQA.from_chain_type(
        llm=ChatOpenAI(model="gpt-4o-mini", temperature=0),
        retriever=vectordb.as_retriever(search_kwargs={"k": 5}),
        return_source_documents=True,
    )
    answer = qa.invoke(query.question)
    sources = [
        {"start": int(d.metadata.get("start", 0)), "text": d.page_content}
        for d in answer["source_documents"]
    ]
    return {"answer": answer["result"], "sources": sources}