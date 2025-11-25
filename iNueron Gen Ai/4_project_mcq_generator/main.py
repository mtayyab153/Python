from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
# from langchain.callbacks import get_gemini_callback
import PyPdf2
import rich



llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

result = llm.invoke("hi there, how are you?")
print(type(result))
rich.print(result)