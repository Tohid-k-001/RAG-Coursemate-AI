from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

# to create a prompt template
from langchain_core.prompts import PromptTemplate

load_dotenv()
data = PyPDFLoader("C:\\Users\\ASUS\\OneDrive\\Desktop\\Codes\\RAG Model\\document_loaders\\GRU.pdf")
docs = data.load()

template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that answers questions based on the provided context."),
        ("human", "{data}")
    ]
)

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2  # Lower temperature is better for factual RAG answers
)

prompt = template.format_messages(data=docs[0].page_content)
result = model.invoke(prompt)
print(result.content)