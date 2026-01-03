# Voice Assistant using OpenAI

A Python-based voice assistant that listens to user input via microphone, processes it using AI models, and responds with synthesized speech.

## Features

- Speech-to-Text: Uses Google Speech Recognition for transcribing audio input.
- AI Processing: Integrates with OpenAI GPT-3.5-turbo for generating responses.
- Text-to-Speech: Employs pyttsx3 for voice output.
- Wake Word Detection: Optional wake word activation using Porcupine.
- Alternative Backend: Support for Bing Chat (EdgeGPT) as an alternative to OpenAI.

## Requirements

- Python 3.8 or higher
- OpenAI API key (for OpenAI integration)
- Bing authentication cookies (for Bing Chat integration, optional)
- Microphone for audio input
- Speakers or headphones for audio output

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/2300032509/voice-assistant.git
   cd voice-assistant
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

   If `requirements.txt` is not present, install the following packages manually:
   - `speech_recognition`
   - `pyttsx3`
   - `openai`
   - `EdgeGPT` (for Bing Chat)
   - `responsive_voice` (for Bing Chat TTS)
   - `pvporcupine` (for wake word)
   - `pyaudio`

3. Set up API keys:
   - For OpenAI: Replace `"your_api_key"` in `main.py` with your OpenAI API key.
   - For Bing Chat: Obtain Bing authentication cookies and save them in `cookies.json`.
   - For Porcupine: Obtain an access key and update the path to your wake word model.

## Usage

### Basic Voice Assistant (OpenAI)

Run the main script:
```
python main.py
```

The assistant will start listening. Speak into the microphone, and it will respond via voice. Say "exit", "quit", or "stop" to end the session.

### Advanced Voice Assistant (Bing Chat with Wake Word)

Run the STT script:
```
python STT.py
```

This version uses wake word detection. Configure the wake word path and access key in the script.

## Configuration

- Adjust TTS settings in `main.py` (rate, volume).
- Modify AI parameters (model, temperature, etc.) in the `ask_gpt` function.
- For Bing Chat, customize the conversation style in `process` function.

## Files

- `main.py`: Basic voice assistant using OpenAI.
- `STT.py`: Advanced version with wake word and Bing Chat.
- `gpt_voice.py`: Additional GPT integration script.
- `main_old.py`: Older version of the main script.
- `cookies_clean.json`: Template for Bing cookies.

## Contributing

Contributions are welcome. Please fork the repository and submit a pull request.

## License

This project is licensed under the MIT License.