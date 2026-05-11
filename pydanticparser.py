from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

# 1. Define schema using Pydantic instead of ResponseSchema
class FactSchema(BaseModel):
    name: str = Field(description="name of the person")
    age: str = Field(description="age of the person")
    city: str = Field(description="city of the person")

# 2. Setup model and parser
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Pro",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

parser=PydanticOutputParser(pydantic_object=FactSchema)

# 3. Define chain
template = PromptTemplate(
    template="give the name ,age,city of a fictional {place} person.\n{format_instructions}",
    input_variables=['place'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

chain = template | model | parser

# 4. Invoke
result = chain.invoke({'place': 'African'})
print(result)
