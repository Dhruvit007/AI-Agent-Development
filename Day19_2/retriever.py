from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader


# loader = TextLoader(
#     "Microservices using ASP.NET Core Web API.pdf",
#     encoding="utf-8"
# )

loader = PyPDFLoader(
     "Microservices using ASP.NET Core Web API.pdf"
)

documents = loader.load()

print(f"Loaded {len(documents)} pages. Sample: {documents[0].page_content[:200]}")

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 50
)

chunks = splitter.split_documents(documents)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = FAISS.from_documents(
    chunks,
    embeddings
)


retriver = vector_store.as_retriever()
