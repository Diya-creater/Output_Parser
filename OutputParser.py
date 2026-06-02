from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-3.5-turbo"
    )
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a question paper generator"),
        ("user", "Generator a question paper for the topic{topic} with question type{type} and total marks{marks}")
    ]
)

chain= prompt | llm

response= chain.invoke({
    "topic": "python",
    "marks": 50,
    "type": "MCQ"
})

print(response)
