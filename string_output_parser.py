from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-3.5-turbo"
)

prompts = ChatPromptTemplate.from_messages([
    ("system","You are question paper generator. Generate question paper in string format"),
    ("user", "Generate question paper on topic {topic}, question tyepe{type} , and total marks{marks}.")
])

parser= StrOutputParser()

chain = prompts | llm | parser

response= chain.invoke(
    {
    "topic": "python",
    "type": "Mcq",
    "marks": 50
    }
)

print(response)