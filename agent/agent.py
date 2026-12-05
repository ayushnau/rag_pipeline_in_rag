import ollama
from retrieval.retrieve import search_knowledge_base # Your generic tool
from helper.retry_decorator import retry




@retry(retry=3)
def call_llm(messages, tools, stream):
    response = ollama.chat(
        model="llama3.2",
        messages=messages,
        tools=tools,
        stream=stream
        )
    return response



def run_cli_agent():
    print("🤖 Agent is ready! Type 'exit' or 'quit' to stop.")
    print("-" * 50)

    # 1. Initialize the conversation history OUTSIDE the loop
    # This is the agent's "memory".
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. You have access to an internal knowledge base via a tool. If the user asks a question that requires specific information from the documents, use the tool. If they ask a general question, answer normally."
        }
    ]

    tools = [
        {
            "type": "function",
            "function": {
                "name": "search_knowledge_base",
                "description": "Search the internal document database for information.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "The search query."}
                    },
                    "required": ["query"]
                }
            }
        }
    ]

    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
        if not user_input:
           print("please enter something heroooo!!")
           continue

        messages.append({"role": "user", "content": user_input})

        # response = ollama.chat(
        #     model="llama3.2",
        #     messages=messages,
        #     tools=tools
        # )
        response = call_llm(messages, tools, False)

        if not response.message.tool_calls:
            print(f"\nAgent: {response.message.content}")
            messages.append({"role": "assistant", "content": response.message.content})
            continue


        while response.message.tool_calls:
            print("\n[Agent is searching the database...]")
            
            for tool in response.message.tool_calls:
                if tool.function.name == "search_knowledge_base":
                    search_query = tool.function.arguments.get("query")
                    
                    # Execute the tool
                    tool_result = search_knowledge_base(search_query)
                    
                    # Append the agent's intent to use the tool
                    messages.append(response.message)
                    
                    # Append the tool's output to the history
                    messages.append({
                        "role": "tool",
                        "content": str(tool_result),
                        "name": "search_knowledge_base"
                    })


            # response = ollama.chat(
            #     model="llama3.2",
            #     messages=messages,
            #     tools=tools
            #     )
            response = call_llm(messages, tools, False)

            
            # Call LLM again so it can read the tool results
            print("\nAgent: ", end="", flush=True) # end is we are preving the chunks to be printed /n in between and then flush so that the current complete buffer is printed 
            full_response_text = ""
            # stream = ollama.chat(
            #     model="llama3.2",
            #     messages=messages,
            #     tools=tools,
            #     stream=True
            # )
            stream = call_llm(messages, tools, True)

            for chunk in stream:
                content = chunk['message']['content']
                print(content, end="", flush=True)
                full_response_text += content

            print()
            messages.append({"role": "assistant", "content": full_response_text})



if __name__ == "__main__":
    run_cli_agent()