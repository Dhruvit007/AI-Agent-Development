from retriever import retriver

results = retriver.invoke(
    "what is mcp"
)

for result in results:
    print("\n-- documents --")
    print(result.page_content)