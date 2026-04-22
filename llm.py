from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models.chat_models import BaseChatModel
from dotenv import load_dotenv
import os

load_dotenv()
project = os.getenv('GOOGLE_CLOUD_PROJECT')

llm =  ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash-lite",
    vertexai = True,
    project = project
)

def ask_llm(model :str) -> BaseChatModel:
    return llm

ques = ask_llm("gemini")

response = ques.invoke([
    HumanMessage(content="What is the capital of france?")
])

print(response.content)

