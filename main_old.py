import asyncio
import re
import pyttsx3
from openai import AsyncOpenAI

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)  # Speaking speed
engine.setProperty('volume', 1)  # Volume 0.0 to 1.0

async def main():
    client = AsyncOpenAI()

    print("Ask AI (type 'exit' to quit):")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            print("Goodbye! 👋")
            break

        # Send user input to AI
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful and friendly assistant."},
                {"role": "user", "content": user_input}
            ]
        )

        # Extract AI's answer
        ai_response = response.choices[0].message.content
        ai_response = re.sub(r"\[\^\d+\^\]", "", ai_response)

        print("\nAI: ", ai_response, "\n")

        # Speak out the AI response
        engine.say(ai_response)
        engine.runAndWait()

if __name__ == "__main__":
    asyncio.run(main())
