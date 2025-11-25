from langchain.document_loaders import PyPDFDirectoryLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.chains import RetrievalQA


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# load data from pdfs
loader = PyPDFDirectoryLoader("pdfs")
data = loader.load()
# print(data)

# split data into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=20)
text_chunks = text_splitter.split_documents(data)
# print(f"Number of text chunks: {len(text_chunks)}")
# print(text_chunks[10].page_content)

# embedding model
embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

# persist embeddings in Chroma
vectorstore = Chroma.from_documents(
    documents=text_chunks,
    embedding=embedding,
    persist_directory="chroma_db"
)
# Persist the vectorstore
vectorstore.persist()

# Initialize the vector store
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embedding)

# Create a retrieval chain
# retriever = vectorstore.as_retriever()

# docs = retriever.get_relevant_documents("Tell me how Test Cricket is different from ODI?")
# print(f"Number of documents retrieved: {len(docs)}")
# print(docs)

# Create a RetrievalQA chain
qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever()
)

print(qa.run("Tell me how Test Cricket is different from ODI?"))