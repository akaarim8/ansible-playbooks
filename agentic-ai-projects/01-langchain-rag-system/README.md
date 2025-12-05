# LangChain RAG (Retrieval-Augmented Generation) System

## Overview
Production-ready Retrieval-Augmented Generation system using LangChain, vector databases, and LLMs for question-answering over custom documents.

## What This Project Does
Imagine having a super-smart assistant that has read all your company documents and can answer any question about them instantly. RAG combines AI language models with a search system that finds relevant information from your documents to give accurate, context-aware answers.

## Key Concepts

### What is RAG?
**RAG = Retrieval + AI Generation**

1. **Retrieval**: Find relevant documents/chunks from your knowledge base
2. **Augmentation**: Add that context to your question  
3. **Generation**: AI generates an answer using both your question and the context

### Why RAG?
- **Up-to-date info**: AI uses your latest documents, not just training data
- **Factual**: Grounded in your actual documents
- **Transparent**: Can show sources
- **Cost-effective**: No need to fine-tune large models

## Architecture

```
User Question → Embedding → Vector Search → Relevant Docs → LLM → Answer
                                                ↓
                                          Source Citations
```

## Components
- **LangChain**: Framework for building LLM applications
- **OpenAI/Anthropic**: LLM for generation
- **Chroma/Pinecone**: Vector database for document storage
- **Sentence Transformers**: Text embeddings
- **FastAPI**: REST API interface
- **Streamlit**: Web UI

## Project Structure
```
├── data/
│   ├── documents/        # Your documents (PDF, TXT, etc.)
│   └── processed/        # Processed chunks
├── src/
│   ├── ingest.py        # Document loading and chunking
│   ├── embeddings.py    # Create embeddings
│   ├── retriever.py     # Search functionality
│   ├── chain.py         # RAG chain logic
│   └── api.py          # FastAPI server
├── ui/
│   └── streamlit_app.py # Web interface
├── docker-compose.yml
└── requirements.txt
```

## Quick Start

### 1. Install Dependencies
```bash
pip install langchain openai chromadb sentence-transformers \
    fastapi uvicorn streamlit pypdf python-docx
```

### 2. Set Up Environment
```bash
export OPENAI_API_KEY="your-api-key-here"
```

### 3. Ingest Documents
```bash
python src/ingest.py --data-dir ./data/documents
```

### 4. Start the API
```bash
python src/api.py
```

### 5. Launch UI
```bash
streamlit run ui/streamlit_app.py
```

## Complete Implementation

### Document Ingestion
```python
# src/ingest.py
from langchain.document_loaders import (
    PyPDFLoader,
    TextLoader,
    DirectoryLoader
)
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
import os

class DocumentIngestion:
    def __init__(self, data_dir="data/documents", persist_dir="data/vectordb"):
        self.data_dir = data_dir
        self.persist_dir = persist_dir
        self.embeddings = OpenAIEmbeddings()
        
    def load_documents(self):
        """Load documents from directory"""
        loaders = {
            '.pdf': PyPDFLoader,
            '.txt': TextLoader,
        }
        
        documents = []
        for file in os.listdir(self.data_dir):
            file_path = os.path.join(self.data_dir, file)
            ext = os.path.splitext(file)[1]
            
            if ext in loaders:
                loader = loaders[ext](file_path)
                documents.extend(loader.load())
        
        print(f"Loaded {len(documents)} documents")
        return documents
    
    def split_documents(self, documents):
        """Split documents into chunks"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        print(f"Split into {len(chunks)} chunks")
        return chunks
    
    def create_vectorstore(self, chunks):
        """Create vector database"""
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_dir
        )
        vectorstore.persist()
        print("Vector store created and persisted")
        return vectorstore
    
    def run_pipeline(self):
        """Run full ingestion pipeline"""
        documents = self.load_documents()
        chunks = self.split_documents(documents)
        vectorstore = self.create_vectorstore(chunks)
        return vectorstore

if __name__ == "__main__":
    ingestion = DocumentIngestion()
    ingestion.run_pipeline()
```

### RAG Chain
```python
# src/chain.py
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

class RAGChain:
    def __init__(self, persist_dir="data/vectordb"):
        self.embeddings = OpenAIEmbeddings()
        self.vectorstore = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings
        )
        
        # Create custom prompt
        self.prompt_template = """Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.
Always cite the source document when providing an answer.

Context: {context}

Question: {question}

Answer with citations:"""
        
        self.PROMPT = PromptTemplate(
            template=self.prompt_template,
            input_variables=["context", "question"]
        )
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model_name="gpt-3.5-turbo",
            temperature=0
        )
        
        # Create retrieval chain
        self.chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(
                search_kwargs={"k": 4}
            ),
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.PROMPT}
        )
    
    def query(self, question: str):
        """Query the RAG system"""
        result = self.chain({"query": question})
        
        return {
            "answer": result["result"],
            "sources": [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in result["source_documents"]
            ]
        }
    
    def similarity_search(self, question: str, k: int = 4):
        """Direct similarity search"""
        docs = self.vectorstore.similarity_search(question, k=k)
        return docs

# Usage example
if __name__ == "__main__":
    rag = RAGChain()
    
    question = "What is the company's return policy?"
    result = rag.query(question)
    
    print(f"Question: {question}")
    print(f"\nAnswer: {result['answer']}")
    print(f"\nSources:")
    for i, source in enumerate(result['sources'], 1):
        print(f"{i}. {source['metadata']}")
```

### FastAPI Server
```python
# src/api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from chain import RAGChain
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="RAG API",
    description="Retrieval-Augmented Generation API",
    version="1.0.0"
)

# Initialize RAG system
rag = None

@app.on_event("startup")
async def startup_event():
    global rag
    try:
        rag = RAGChain()
        logger.info("RAG system initialized")
    except Exception as e:
        logger.error(f"Failed to initialize RAG: {e}")
        raise

class QueryRequest(BaseModel):
    question: str
    k: int = 4  # Number of documents to retrieve
    
    class Config:
        schema_extra = {
            "example": {
                "question": "What is the company's return policy?",
                "k": 4
            }
        }

class Source(BaseModel):
    content: str
    metadata: dict

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]

@app.get("/")
async def root():
    return {
        "message": "RAG API",
        "version": "1.0.0",
        "endpoints": ["/query", "/health"]
    }

@app.get("/health")
async def health_check():
    if rag is None:
        raise HTTPException(status_code=503, detail="RAG system not initialized")
    return {"status": "healthy"}

@app.post("/query", response_model=QueryResponse)
async def query(request: QueryRequest):
    """Query the RAG system"""
    if rag is None:
        raise HTTPException(status_code=503, detail="RAG system not initialized")
    
    try:
        result = rag.query(request.question)
        return QueryResponse(
            answer=result["answer"],
            sources=[
                Source(content=s["content"], metadata=s["metadata"])
                for s in result["sources"]
            ]
        )
    except Exception as e:
        logger.error(f"Query error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search")
async def search(request: QueryRequest):
    """Direct similarity search"""
    if rag is None:
        raise HTTPException(status_code=503, detail="RAG system not initialized")
    
    try:
        docs = rag.similarity_search(request.question, k=request.k)
        return {
            "results": [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in docs
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Streamlit UI
```python
# ui/streamlit_app.py
import streamlit as st
import requests
import json

st.set_page_config(
    page_title="RAG Q&A System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 RAG Question Answering System")
st.markdown("Ask questions about your documents and get AI-powered answers with sources!")

# API endpoint
API_URL = "http://localhost:8000"

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    num_sources = st.slider("Number of sources", 1, 10, 4)
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This system uses RAG to answer questions based on your documents.")

# Main area
question = st.text_input(
    "Ask a question:",
    placeholder="e.g., What is the company's return policy?"
)

if st.button("Get Answer", type="primary"):
    if question:
        with st.spinner("Searching and generating answer..."):
            try:
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": question, "k": num_sources}
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Display answer
                    st.markdown("### 📝 Answer")
                    st.success(result["answer"])
                    
                    # Display sources
                    st.markdown("### 📚 Sources")
                    for i, source in enumerate(result["sources"], 1):
                        with st.expander(f"Source {i}: {source['metadata'].get('source', 'Unknown')}"):
                            st.markdown(source["content"])
                            st.json(source["metadata"])
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Error connecting to API: {e}")
    else:
        st.warning("Please enter a question")

# Example questions
st.markdown("---")
st.markdown("### 💡 Example Questions")
examples = [
    "What is the main topic of the documents?",
    "Summarize the key points",
    "What are the pricing details?",
]
for example in examples:
    if st.button(example):
        st.experimental_rerun()
```

## Advanced Features

### 1. Multi-Query Retrieval
```python
from langchain.retrievers.multi_query import MultiQueryRetriever

retriever = MultiQueryRetriever.from_llm(
    retriever=vectorstore.as_retriever(),
    llm=llm
)
# Generates multiple variations of the query for better retrieval
```

### 2. Conversational RAG (with memory)
```python
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=vectorstore.as_retriever(),
    memory=memory
)
```

### 3. Hybrid Search (Vector + Keyword)
```python
from langchain.retrievers import BM25Retriever, EnsembleRetriever

bm25_retriever = BM25Retriever.from_documents(documents)
vector_retriever = vectorstore.as_retriever()

ensemble_retriever = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.5, 0.5]
)
```

## Best Practices

### Document Processing
- **Chunk size**: 500-1000 tokens works well
- **Overlap**: 10-20% overlap prevents context loss
- **Metadata**: Add source, date, author to chunks
- **Cleaning**: Remove headers/footers, fix encoding

### Retrieval
- **k value**: Start with 4-6 documents
- **Similarity threshold**: Filter low-relevance docs
- **Reranking**: Use cross-encoder for better ranking
- **Diversity**: MMR (Maximal Marginal Relevance) for diverse results

### Generation
- **Temperature**: 0 for factual, 0.7 for creative
- **System prompt**: Emphasize citing sources
- **Context length**: Monitor token usage
- **Fallback**: Handle "I don't know" gracefully

## Common Issues & Solutions

### Poor Answer Quality
- Increase k (retrieve more documents)
- Improve chunking strategy
- Add document metadata
- Use better embeddings model

### Slow Performance
- Cache embeddings
- Use smaller embedding models
- Implement async processing
- Add Redis for caching

### Hallucinations
- Lower temperature
- Stronger source-grounding prompts
- Return source quotes
- Implement fact-checking

## Cost Optimization
- Use open-source embeddings (sentence-transformers)
- Cache common queries
- Use cheaper models for retrieval, better for generation
- Batch processing for ingestion
