from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2  # Lower temperature is better for factual RAG answers
)

result = model.invoke("hello")
print(result.content)