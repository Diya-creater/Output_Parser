from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv

load_dotenv()

app =FastAPI()

que=[]

class question(BaseModel):
    questions:str
    options: list[str]
    answer: str

class question_paper(BaseModel):
    topic: str
    passing_marks: int
    questions: list[question]

class question_paperBody(BaseModel):
    topic: str
    type: str
    marks: int

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    # api_key=('OPENAI_API_KEY')
)

prompt =ChatPromptTemplate.from_messages(
    [
        ("system","You are a question paper generator.{format}"),
        ("user","Generate a Question paper of topic {topic}, question type is {type} and total marks is {marks}")
    ]
)

parser=PydanticOutputParser(pydantic_object= question_paper)

chain = prompt | llm | parser

@app.post("/PostQuestionPaper/")
def create_questionpaper(questions: question_paperBody):

    response=chain.invoke({
        "topic": questions.topic,
        "type": questions.type,
        "marks": questions.marks,
        "format": parser.get_format_instructions()
    })

    print(response)
    return{
        "msg":"Question Paper generated successfully.",
        "data": que,
        "questionpaper": response
    }