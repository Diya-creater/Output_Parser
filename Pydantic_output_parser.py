from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv

load_dotenv()

class question(BaseModel):
    question: str
    options: str
    answer: str

class question_paper(BaseModel):
    topic: str
    passing_marks: int
    question: list[question]

llm =  ChatOpenAI(
    model="gpt-3.5-turbo"
)

prompts= ChatPromptTemplate([
    ("system", "You are a question paper generator.{format}"),
    ("user","Generate question paper of topic{topic}, question type is {type}, and total marks{marks}." )
])

parser=PydanticOutputParser(pydantic_object=question_paper)

chain= prompts| llm| parser

response= chain.invoke({
    "topic": "python",
    "type": "MCQ",
    "marks": 50,
    "format":parser.get_format_instructions()
})

print(response)