from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver
import os

MODEL_NAME = "openai/gpt-oss-120b"
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY","").strip()
model       = ChatGroq(
    api_key=GROQ_API_KEY,
    model="openai/gpt-oss-120b",   
    temperature=1.7,
)
checkpointer = InMemorySaver()
 
