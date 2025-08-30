from src.model import get_model

def main():
    model = get_model() 

    from langchain_core.messages import HumanMessage, SystemMessage

    user_input = input("User: ")

    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content=user_input),
    ]

    print(model.invoke(messages).content)


if __name__ == "__main__":
    main()
