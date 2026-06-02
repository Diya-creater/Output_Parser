from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

llm= ChatOpenAI(
    model="gpt-3.5-turbo"
)

prompts= ChatPromptTemplate([
    ("system"," You are a question paper generator. Generate question paper in Json format"),
    ("user", "Generate question paper of topic{topic} with question type{type} and total marks{marks}.")
]
)

parser= JsonOutputParser()

chain= prompts | llm | parser

response=chain.invoke(
    {
        "topic": "python",
        "type":"MCQ",
        "marks": 50
    }
)

print(response)