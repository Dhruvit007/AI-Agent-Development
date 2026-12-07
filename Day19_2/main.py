#langchain expression language

from model import model
from prompt import prompt
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent
from tools import (current_time, roll_dice, generate_password)
import asyncio
from mcp_tools import client
from langchain_core.tools import tool
from retriever import retriver

# tools = [
#     current_time,
#     roll_dice,
#     generate_password
# ]

@tool
def search_knowledge(question: str) -> str:
    """Search the local knowledge base and return relevant information."""

    documents = retriver.invoke(question)

    return "\n\n".join(
        document.page_content
        for document in documents
    )
async def main():
    mcp_tools = await client.get_tools()
    
    tools = mcp_tools + [
        search_knowledge
    ]

    agent = create_agent(
        model=model,
        tools = tools,
        system_prompt="You are a helpful assistant. You have access to local PDF documents via the 'search_knowledge' tool. Always call 'search_knowledge' before answering questions about microservices or your PDFs."
    )

    result = await agent.ainvoke({
        "messages":[
            {
                "role":"user",
                "content":"important skills mentioned in your microservice PDFs"
            }
        ]
    })


    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())

# model_with_tools = model.bind_tools(tools)
# response = model_with_tools.invoke("what is current time")
# parser = StrOutputParser();


# chain = (prompt | model | parser)
# response = chain.invoke({"question":"Explain what an AI agent is in two sentences."})

# print(response.tool_calls())