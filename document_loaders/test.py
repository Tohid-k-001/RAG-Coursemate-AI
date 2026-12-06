from langchain_community.document_loaders import TextLoader

from langchain_text_splitters import CharacterTextSplitter
splitter = CharacterTextSplitter(
    separator= "",
    chunk_size = 1000,
    chunk_overlap=1
)


data = TextLoader("C:\\Users\\ASUS\\OneDrive\\Desktop\\Codes\\RAG Model\\document_loaders\\notes.txt")
docs = data.load()

# Character Text Splitter
chunks = splitter.split_documents(docs)

print("length of splitter ", len(chunks))


# split by tokens


# actual content of the document
print(docs[0].page_content)

print(len(docs))

