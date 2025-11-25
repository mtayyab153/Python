import os
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferWindowMemory

os.environ["GOOGLE_API_KEY"] = "your_api_key_here"

llm = GoogleGenerativeAI(model="gemini-2.5-flash")

memory = ConversationBufferWindowMemory(k=5)  # Using a window buffer memory with a size of 3

conversation_chain = ConversationChain(
    llm=llm,
    memory=memory
)

print(conversation_chain.run("Can you tell me who won the first cricket world cup? Don't provide any other information."))
print(conversation_chain.run("What is the capital of France? Don't provide any other information."))
print(conversation_chain.run("What is the largest mammal? Don't provide any other information."))
print(conversation_chain.run("What is the boiling point of water? Don't provide any other information."))
print(conversation_chain.run("Who was the captain of losing team? Don't provide any other information."))
