from model import model
from retriever import retriver
from prompt import prompt
from langchain_core.output_parsers import StrOutputParser

def get_context(question):
    documents = retriver.invoke(question)
    return "\n\n".join(document.page_content for document in documents)



chain = (
    {
        "context" : get_context,
        "question" : lambda x : x
    }
    | prompt
    | model
    |StrOutputParser()
)

answer = chain.invoke("What is mcp")

print(answer)