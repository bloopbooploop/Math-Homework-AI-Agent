# main.py

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI 
from langchain.tools import tool
from langgraph.prebuilt  import create_react_agent
from dotenv import load_dotenv

load_dotenv()

# tools to perform basic mathematic operations (-, +, *, /)
@tool
def calculate_add(a: float, b: float) -> str:
    """Useful for performing basic arithmeric calculations with numbers."""
    return f"The sum of {a} and {b} is {a + b}"
def calculate_minus(a: float, b: float) -> str:
    """Useful for performing basic arithmeric calculations with numbers."""
    return f"The difference of {a} and {b} is {a - b}"
def calculate_multiply(a: float, b: float) -> str:
    """Useful for performing basic arithmeric calculations with numbers."""
    return f"The product of {a} and {b} is {a * b}"
def calculate_divide(a: float, b: float) -> str:
    """Useful for performing basic arithmeric calculations with numbers."""
    if b == 0:
        return "Error: Division by zero is undefined."
    return f"The quotient of {a} and {b} is {a / b}"

def main():
    model = ChatOpenAI(temperature=0)

    tools = [calculate_add, calculate_minus, calculate_multiply, calculate_divide] 

    # limit responses to math only
    system_message = SystemMessage(content="""
    You are a Math Homework Assistant. Only answer math-related questions.
    If the question is not math-related, politely respond:
    "I'm sorry, I can only help with math homework."
    """)

    agent_executor = create_react_agent(model, tools) 

    print("Welcome to AI Math Homework Assistant! Type 'byebye' to exit.")
    print("How can I assist you with your math homework today?")

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'byebye':
            print("Goodbye! Have a great day!")
            break
        
        print("Assistant: ", end="")
        for chunk in agent_executor.stream( 
            {"messages": [
                system_message, 
                HumanMessage(content=user_input)]} 
        ):
            if "agent" in chunk and "messages" in chunk["agent"]: # check if there is an agent response and if it is, check the chunk if contains any messages
                for message in chunk["agent"]["messages"]: # iterate through the messages in the chunk
                    print(message.content, end="") # it will print the response in chunks as it is generated (typing word by word like ChatGPT)
        print()

if __name__ == "__main__":
    main()
