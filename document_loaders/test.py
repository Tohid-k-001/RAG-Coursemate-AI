from langchain_community.document_loaders import TextLoader

data = TextLoader("C:\\Users\\ASUS\\OneDrive\\Desktop\\Codes\\RAG Model\\document_loaders\\notes.txt")

docs = data.load()

print(docs[0].page_content)
