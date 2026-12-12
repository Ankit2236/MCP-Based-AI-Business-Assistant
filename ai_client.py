
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import ElicitResult
import os
import asyncio

from dotenv import load_dotenv
from google import genai
from google.genai import types

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

async def handle_elicitation(context, params):

    print("\n========== HUMAN APPROVAL ==========")
    print(params.message)

    answer = input("\nApprove this task? (yes/no): ").strip().lower()

    if answer == "yes":
        return ElicitResult(
            action="accept",
            content={"approved": True}
        )

    return ElicitResult(action="decline")
async def main():

    server_params = StdioServerParameters(
        command=os.sys.executable,
        args=["server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(
    read,
    write,
    elicitation_callback=handle_elicitation
) as mcp_session:

            await mcp_session.initialize()

            print("\nConnected to MCP Server!")

            async with genai.Client(api_key=API_KEY).aio as ai_client:

                print("Connected to Gemini AI!")
                print("\n========== AI BUSINESS ASSISTANT ==========")
                print("Ask your business questions.")
                print("Type 'exit' to quit.\n")

                chat = ai_client.chats.create(
                    model="gemini-3.5-flash-lite",
                    config=types.GenerateContentConfig(
    tools=[mcp_session],
    temperature=0,
    system_instruction=(
        "You are a Business Assistant connected to internal business tools. "
        "For questions about business documents, policies, projects, or tasks, "
        "you MUST use the relevant MCP tool before answering. "
        "Use search_documents_tool for document and policy questions. "
        "Use lookup_project_task_tool for project and task questions. "
        "Base business-specific answers only on tool results. "
        "Never invent policies, timelines, task details, or business facts. "
        "If no relevant information is returned, say the information was not found."
        "If the user asks to create a task, use the create_task tool. "
"Never claim a task was created unless the tool confirms success. "
"Never bypass human approval."
    )
)
                )

                while True:

                    user_query = input("\nYou: ").strip()

                    if user_query.lower() in ["exit", "quit"]:
                        print("\nGoodbye!")
                        break

                    if not user_query:
                        continue

                    try:
                        response = await chat.send_message(
                            user_query
                        )

                        print("\nGemini:", response.text)

                    except Exception as error:
                        print("\nError:", error)


if __name__ == "__main__":
    asyncio.run(main())
