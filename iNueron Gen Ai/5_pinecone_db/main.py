from langchain.document_loaders import PyPDFDirectoryLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.vectorstores import Pinecone
from langchain.chains import RetrievalQA
from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore
import os
import time

# Set your Pinecone API key (replace with your actual key)
os.environ["PINECONE_API_KEY"] = "api_key"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# load data from pdfs
loader = PyPDFDirectoryLoader("pdfs")
data = loader.load()


# split data into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=20)
text_chunks = text_splitter.split_documents(data)

# embedding model
embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
# vector = embedding.embed_query("How are you?")
# print(vector)
# print(len(vector))

# store embeddings in Pinecone
# Initialize Pinecone
pc =  Pinecone(api_key=os.environ["PINECONE_API_KEY"])

index_name = "langchain-pinecone-test1"

# Detect embedding dimension dynamically
test_vector = embedding.embed_query("testing")
embedding_dim = len(test_vector)
print(f"Embedding dimension: {embedding_dim}")

# Check if index exists and delete if it does
if index_name in [idx["name"] for idx in pc.list_indexes()]:
    pc.delete_index(index_name)

# Create index if it doesn't exist
if index_name not in [index["name"] for index in pc.list_indexes()]:
    pc.create_index(
        name=index_name,
        dimension=embedding_dim,  # Must match embedding output
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )

while not pc.describe_index(index_name).status["ready"]:
        print("[INFO] Waiting for index to be ready...")
        time.sleep(2)

# Store documents in Pinecone via LangChain
vectorstore = PineconeVectorStore.from_documents(
    documents=text_chunks,
    embedding=embedding,
    index_name=index_name
)

# Create a retriever from the vectorstore to return similar documents
# retriever = vectorstore.asimilarity_search("What is the purpose of this document?")
# print(retriever)

qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever()
)

print(qa.run("Tell me how Test Cricket is different from ODI?"))
