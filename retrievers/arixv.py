from langchain_community.retrievers import ArxivRetriever

# create the retriever
retriever = ArxivRetriever(  # type: ignore[call-arg]
    load_max_docs=2,
    get_full_documents=False,
)

# query arxiv
docs = retriever.invoke("large language models")

# print results
for i, doc in enumerate(docs):
    print(f"\nResult {i+1}")
    print("Title:", doc.metadata.get("Title"))
    print("Authors:", doc.metadata.get("Authors"))
    print("Summary:", doc.page_content[:500])  # print first 500 characters