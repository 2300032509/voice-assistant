import asyncio
import speech_recognition as sr
import pyttsx3
import re
from openai import AsyncOpenAI

# ====== CONFIGURE YOUR OPENAI API KEY ======
client = AsyncOpenAI(api_key="your_api_key")  # <--- replace with your key

# ====== Initialize TTS engine ======
engine = pyttsx3.init()
engine.setProperty('rate', 180)  # speaking speed
engine.setProperty('volume', 1)  # volume 0.0 to 1.0

# ====== Initialize speech recognizer ======
recognizer = sr.Recognizer()


async def ask_gpt(prompt: str) -> str:
    """
    Sends a prompt to OpenAI GPT and returns the response text.
    """
    response = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,
        max_tokens=200,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
    )
    answer = response.choices[0].message.content
    # Remove citations like [^1^]
    answer = re.sub(r"\[\^\d+\^\]", "", answer)
    return answer


def speak(text: str):
    """
    Speaks out the given text using pyttsx3.
    """
    engine.say(text)
    engine.runAndWait()


def listen() -> str:
    """
    Listens to microphone input and returns the transcribed text.
    """
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except Exception as e:
        print(f"Error recognizing speech: {e}")
        return ""


async def main():
    print("Voice assistant started! Say 'exit' to quit.\n")

    while True:
        user_input = listen()
        if user_input.strip().lower() in ["exit", "quit", "stop"]:
            print("See you later! 👋")
            speak("See you later!")
            break

        if not user_input:
            continue

        # Send to GPT
        response = await ask_gpt(user_input)
        print(f"AI: {response}\n")
        speak(response)


if __name__ == "__main__":
    asyncio.run(main())
