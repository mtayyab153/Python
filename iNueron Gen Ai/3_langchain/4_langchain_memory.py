import os
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

os.environ["GOOGLE_API_KEY"] = "your_key_here"


llm = GoogleGenerativeAI(model="gemini-2.5-flash")

prompt_template_name = PromptTemplate(
    input_variables=["Product"],
    template="What would be a good for a comanay that makes {Product}? Only Provide comany name, no other text."
)

memory = ConversationBufferMemory()


llm_chain = LLMChain(
    llm=llm,
    prompt=prompt_template_name,
    memory=memory
)



print(llm_chain.run("smartphone"))
print(llm_chain.run("cars"))
print(llm_chain.run("windows laptop"))
print(llm_chain.run("wine"))

print(llm_chain.memory)
print(llm_chain.memory.buffer)  # This will print the conversation history stored in memory
print(llm_chain.memory.chat_memory.messages)  # This will print the chat messages in memory