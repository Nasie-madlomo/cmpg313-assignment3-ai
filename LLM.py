from transformers import pipeline
import warnings
warnings.filterwarnings("ignore")

print("Loading lightweight model...(first time may take 2-3 minutes)")
model = pipeline("text-generation", model="distilgpt2")

print("Model ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
         print("Bot: Goodbye!")
         break

    response = model(user_input, max_new_tokens=50, do_sample=True, temperature=0.7)
    bot_reply = response[0]['generated_text']

    if bot_reply.startswith(user_input):
        bot_reply = bot_reply[len(user_input):].strip()

    print(f"Bot: {bot_reply}\n")