from classifier import classify_intent
from router import route_and_respond


def main():

    print("LLM Prompt Router Started")
    print("Type 'exit' to stop\n")

    while True:

        user_input = input("User: ")

        if user_input.lower() == "exit":
            print("Exiting...")
            break

        intent_data = classify_intent(user_input)

        print("\nDetected Intent:", intent_data)

        response = route_and_respond(user_input, intent_data)

        print("\nAI:", response)
        print()


if __name__ == "__main__":
    main()