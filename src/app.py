from dotenv import load_dotenv
from ollama import Client
import streamlit as st
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import os

load_dotenv()
ollama_model = os.getenv("OLLAMA_MODEL")


@st.cache_resource
def get_ollama_client():
    return Client(host="http://localhost:11434")


async def fetch_mcp_tools():
    server_params = StdioServerParameters(
        command="docker", args=["mcp", "gateway", "run", "--catalog", "catalog.yaml"]
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            mcp_tools = await session.list_tools()

            # Map MCP tools to Ollama tools format
            return [
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description,
                        "parameters": t.inputSchema,
                    },
                }
                for t in mcp_tools.tools
            ]


@st.cache_resource
def get_ollama_tools():
    return asyncio.run(fetch_mcp_tools())


@st.cache_data
def get_system_message():
    with open("./prompts/system_prompt.md", "r", encoding="utf-8") as file:
        system_context = file.read()
    return {"role": "system", "content": system_context}


if "messages" not in st.session_state:
    st.session_state.messages = [get_system_message()]

for message in st.session_state.messages:
    message_role = message["role"]
    with st.chat_message(message["role"]):
        match message_role:
            case "assistant":
                st.markdown(message["content"])
            case "user":
                st.write(message["content"])


client = get_ollama_client()
if user_prompt := st.chat_input("Ask me anything..."):
    st.chat_message("user").write(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    try:
        response = client.chat(
            model=ollama_model,
            messages=st.session_state.messages,
            tools=get_ollama_tools(),
        )
        assistant_message = response["message"]
        st.chat_message("assistant").markdown(assistant_message["content"])
        st.session_state.messages.append(assistant_message)
    except Exception as e:
        st.error(f"Ollama error occurred: {e}")
