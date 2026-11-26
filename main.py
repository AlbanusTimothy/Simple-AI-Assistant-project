from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a:float, b:float) -> str:
    """ useful for perfoming basic arithmetic calculations with numbers"""
    print("tool has been called.")
    return f"the sum of {a} and {b} is {a+b}"


@tool 
def  say_hello(name: str) ->str:
    """ useful for greeting user"""
    print("tool has been called")
    return f"hello {name}, i hope that you are well today"






def main():
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    tools = [calculator, say_hello]

    agent_executor = create_agent(model, tools)

    print("Welcome i am your AI assistant. type 'quit' to exit. ")
    print("you can ask me to perform calculations or chat with me. ")


    while True:
        user_input= input("\nYou: ").strip()
        if user_input == 'quit':
            break
        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk  and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                     print(message.content,end ="")
        print()



if __name__ == "__main__":
    main()