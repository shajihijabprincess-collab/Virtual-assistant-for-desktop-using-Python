import action

def main():
    print("Type your queries below (type 'exit' to quit):")
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break
        answer = action.process_user_query(query)
        print("Assistant:", answer)

main()
