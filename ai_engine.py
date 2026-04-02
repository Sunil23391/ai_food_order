from ollama import chat
from tools.cart_tools import add_to_cart, remove_from_cart

TOOLS = {
    "add_to_cart": add_to_cart,
    "remove_from_cart": remove_from_cart
}

SYSTEM_PROMPT = """
You are a Food Ordering Assistant. 
If a tool returns a 'success' status, confirm it to the user.
If a tool returns an 'error' status, EXPLAIN the error to the user clearly (e.g., 'Database connection failed' or 'Item not found').
"""

def ai_chat(messages):
    if not any(m['role'] == 'system' for m in messages):
        messages.insert(0, {"role": "system", "content": SYSTEM_PROMPT})

    response = chat(model="functiongemma", messages=messages, tools=list(TOOLS.values()))

    if response.message.tool_calls:
        # Add the assistant's request to call the tool to history
        messages.append(response.message)
        
        for tool_call in response.message.tool_calls:
            func_name = tool_call.function.name
            args = tool_call.function.arguments
            
            # Execute the tool and get the JSON string (success or error)
            result = TOOLS[func_name](**args)
            
            # CRITICAL: Append the tool result to messages so the AI sees the error
            messages.append({
                "role": "tool", 
                "content": result, 
                "name": func_name
            })

        # Call AI again so it can read the tool's error/success and tell the user
        final_response = chat(model="functiongemma", messages=messages)
        return final_response.message.content
    
    return response.message.content
