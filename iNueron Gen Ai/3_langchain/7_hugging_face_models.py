from langchain import PromptTemplate, HugggingFaceHub, LLMChain
import os

os.environ["HUGGINGFACEHUB_API_TOKEN"] = "your_key_here"

prompt_template = PromptTemplate(
    input_variables=["product"],
    template = "What would be a good for a comanay that makes {Product}? Only Provide comany name, no other text."
)

chain = LLMChain(
    llm=HugggingFaceHub(repo_id="google/flan-t5-large", model_kwargs={"temperature": 0.7}),
    prompt=prompt_template
)

print(chain.run("smartphone"))
print(chain.run("cars"))