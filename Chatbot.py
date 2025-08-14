from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from typing import cast
from json import load, dump
import datetime
from dotenv import dotenv_values
import os

# Load environment variables from the .env file
env_vars = dotenv_values(".env")
Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")
OpenAIAPIKey = env_vars.get("OpenAIAPIKey")

# Initialize the OpenAI client
client = OpenAI(api_key=OpenAIAPIKey)

# Ensure data folder exists
os.makedirs("Data", exist_ok=True)

# Chat history (list of ChatCompletionMessageParam)
messages: list[ChatCompletionMessageParam] = []

# Define system message
System = f"""Hello, I am {Username}, You are a very accurate and advanced AI chatbot named {Assistantname} which also has real-time up-to-date information from the internet.
*** Do not tell time until I ask, do not talk too much, just answer the question.***
*** Reply in only English, even if the question is in Hindi, reply in English.***
*** Do not provide notes in the output, just answer the question and never mention your training data. ***
"""

SystemChatBot: list[ChatCompletionMessageParam] = [
    {"role": "system", "content": System}
]

# Load previous chat log
try:
    with open("Data/ChatLog.json", "r") as f:
        messages = cast(list[ChatCompletionMessageParam], load(f))
except:
    with open("Data/ChatLog.json", "w") as f:
        dump([], f)

# Get real-time date/time info
def RealtimeInformation() -> str:
    now = datetime.datetime.now()
    data = (
        f"Please use this real-time information if needed,\n"
        f"Day: {now.strftime('%A')}\n"
        f"Date: {now.strftime('%d')}\n"
        f"Month: {now.strftime('%B')}\n"
        f"Year: {now.strftime('%Y')}\n"
        f"Time: {now.strftime('%H')} hours : {now.strftime('%M')} minutes : {now.strftime('%S')} seconds.\n"
    )
    return data

# Remove empty lines from AI response
def AnswerModifier(answer: str) -> str:
    return "\n".join([line for line in answer.split("\n") if line.strip()])

# Main chatbot function
def ChatBot(query: str) -> str:
    """Sends the user's query to the chatbot and returns AI's response."""
    global messages
    try:
        # Append user's query
        messages.append({"role": "user", "content": query})

        # Request to OpenAI API
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=SystemChatBot
            + [{"role": "system", "content": RealtimeInformation()}]
            + messages,
            max_tokens=1024,
            temperature=0.7,
            top_p=1,
            stream=True,
        )

        answer = ""
        for chunk in completion:
            if chunk.choices[0].delta.content:
                answer += chunk.choices[0].delta.content

        answer = answer.replace("</s>", "")

        # Append assistant's response
        messages.append({"role": "assistant", "content": answer})

        # Save updated chat log
        with open("Data/ChatLog.json", "w") as f:
            dump(messages, f, indent=4)

        return AnswerModifier(answer)
    except Exception as e:
        print(f"Error: {e}")
        with open("Data/ChatLog.json", "w") as f:
            dump([], f, indent=4)
        messages.clear()
        return ChatBot(query)

# Run chatbot
if __name__ == "__main__":
    while True:
        user_input = input("Enter Your Question: ")
        print(ChatBot(user_input))
