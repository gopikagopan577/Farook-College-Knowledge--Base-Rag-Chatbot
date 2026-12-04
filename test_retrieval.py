from rag_pipeline.retrieval import create_retriever

retriever = create_retriever()

question = "What are the admission requirements at Farook College?"

results = retriever.invoke(question)

print("\nRetrieved documents:", len(results))

for i, doc in enumerate(results, 1):
    print(f"\n--- Result {i} ---")
    print("Source:", doc.metadata.get("file_name"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:500])