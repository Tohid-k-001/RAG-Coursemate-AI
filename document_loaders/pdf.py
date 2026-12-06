from langchain_community.document_loaders import PyPDFLoader
# Best Text splitter for PDF is RecursiveCharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter


data = PyPDFLoader("C:\\Users\\ASUS\\OneDrive\\Desktop\\Codes\\RAG Model\\document_loaders\\GRU.pdf")


# in pdf each doc is 1 single page, so we can load all the pages as docs
docs = data.load()

# Chuncking
# if u have so many pages then u can split the docs into chunks of 1000 characters with 10 characters overlap
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap=10
)

chunks = splitter.split_documents(docs)

print(chunks[0].page_content)
print("length of splitter ", len(chunks))