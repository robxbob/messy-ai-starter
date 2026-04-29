# import streamlit as st
# import asyncio
# from ollama import Client
# from mcp import ClientSession
# from mcp.client.sse import sse_client

# client = Client(host='http://ollama:11434')

# def format_mcp_to_ollama_tools(mcp_tools):
#     return [{
#         "type": "function",
#         "function": {
#             "name": t.name,
#             "description": t.description or "",
#             "parameters": t.inputSchema,
#         }
#     } for t in mcp_tools.tools]

# async def run_data_agent(user_prompt):
#     # Ensure the URL matches your compose service name
#     async with sse_client("http://postgres-mcp:8000/sse") as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
            
#             mcp_tools = await session.list_tools()
#             ollama_tools = format_mcp_to_ollama_tools(mcp_tools)
            
#             messages = [{'role': 'user', 'content': user_prompt}]
            
#             response = client.chat(
#                 model='gemma4:e4b', 
#                 messages=messages,
#                 tools=ollama_tools
#             )

#             message = response.get('message', {})
#             if message.get('tool_calls'):
#                 for tool_call in message['tool_calls']:
#                     tool_name = tool_call['function']['name']
#                     tool_args = tool_call['function']['arguments']
                    
#                     with st.status(f"AI is executing: `{tool_name}`...", expanded=True) as status:
#                         result = await session.call_tool(tool_name, tool_args)
                        
#                         st.write("### Query Results")
#                         for content in result.content:
#                             st.text(content.text)
#                         status.update(label="Query Complete", state="complete")
#             else:
#               st.chat_message("assistant").write(message.get('content'))

# st.set_page_config(page_title="MCP Data Agent", layout="wide")
# st.title("Data Agent")

# user_input = st.chat_input("Ask me anything...")
# st.caption("Ex: Create a pet table with 20 pets. Each pet has a name, age, and type (dog, cat, etc..)")
# if user_input:
#     st.chat_message("user").write(user_input)
#     try:
#         asyncio.run(run_data_agent(user_input))
#     except Exception as e:
#         st.error(f"Agent Error: {e}")