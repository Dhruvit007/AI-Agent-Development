#langchain expression language

from model import model
from prompt import prompt
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent
from tools import (current_time, roll_dice, generate_password)
import asyncio
from mcp_tools import client

# tools = [
#     current_time,
#     roll_dice,
#     generate_password
# ]

async def main():
    tools = await client.get_tools();

    agent = create_agent(
        model=model,
        tools = tools
    )

    result = await agent.ainvoke({
        "messages":[
            {
                "role":"user",
                "content":"What is current time, and generate a password"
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