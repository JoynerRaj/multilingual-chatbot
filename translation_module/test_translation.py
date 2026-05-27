from language_detector import detect_language

from translator import process_translation

user_input = input("Enter message: ")

language = detect_language(user_input)

ai_response = "I am your multilingual chatbot"

response = process_translation(
    user_input,
    language,
    ai_response
)

print("\nFinal Response:\n")

print(response)