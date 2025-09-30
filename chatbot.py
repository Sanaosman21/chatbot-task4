
def get_reply(user_input):
    user_input = user_input.lower()
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

def chatbot():
    print("Welcome to the Basic Chatbot! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Bot:", reply)
        if user_input.lower() == "bye":
            break

chatbot()
# import openai

# openai.api_key = "open-ai-api"


# def get_bot_response(user_input):
#     response = openai.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": user_input}]
#     )
#     return response.choices[0].message.content

# print("Chatbot started. Type 'bye' to exit.")
# while True:
#     user_input = input("You: ")
#     if user_input.lower() == "bye":
#         print("Bot: Goodbye!")
#         break
#     answer = get_bot_response(user_input)
#     print("Bot:", answer)
