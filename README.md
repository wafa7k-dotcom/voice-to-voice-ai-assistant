# voice-to-voice-ai-assistant
A Voice-to-Voice AI Assistant that converts user speech to text, processes it with an LLM (Cohere), and converts the response back to speech using Whisper and gTTS.

A project that builds a voice assistant that receives the user's speech, understands it, thinks of an appropriate response, then replies back with audible speech — through 3 sequential stages.

##  Project Concept

```
 User's voice
      │
      ▼
1) Speech-to-Text  (Whisper)   →  Convert speech to text
      │
      ▼
2) LLM Processing  (Cohere)    →  Generate an appropriate response from the text
      │
      ▼
3) Text-to-Speech  (gTTS)      →  Convert the response back to speech
      │
      ▼
 Audio response to the user
```

##  Project Structure

```
voice-assistant/
├── src/
│   ├── stt.py      # Step 1: Record audio and convert it to text
│   ├── llm.py       # Step 2: Send text to the Cohere model and generate a response
│   ├── tts.py       # Step 3: Convert the model's response to speech and play it
│   └── main.py      # Main file linking the three steps together
├── requirements.txt # Required libraries
├── .env.example     # Sample file for secret API keys
└── README.md
```

## ⚙️ Tools Used and Why

| Stage | Tool | Reason |
|---|---|---|
| Speech-to-Text | `faster-whisper` | Runs locally without internet, free, and accurate with Arabic |
| LLM Processing | `Cohere` (Command R+ model) | Easy-to-use API, supports multi-turn conversation |
| Text-to-Speech | `gTTS` (Google Text-to-Speech) | Simple, free, and produces good-quality Arabic speech |

Any tool can be swapped for another the same way (e.g. OpenAI Whisper API instead of faster-whisper, or ElevenLabs instead of gTTS) without changing the project structure.

## 🔧 Installation and Setup

### 1. Clone the project
```bash
git clone https://github.com/USERNAME/voice-assistant.git
cd voice-assistant
```

### 2. Create a virtual environment and install libraries
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Set up your Cohere API key
1. Sign up for free at the [Cohere Dashboard](https://dashboard.cohere.com/api-keys) and get an API key.
2. Copy `.env.example` and rename it to `.env`.
3. Add your key inside the file:
```
COHERE_API_KEY=your_key_here
```

### 4. Run the assistant
```bash
cd src
python main.py
```
Recording will start automatically for 5 seconds, then it will display the extracted text, then the model's response, then it will play the audio reply.

##  Detailed Explanation of Each Step

**1) `stt.py` — Speech to Text**
The `record_audio()` function records audio from the microphone and saves it as `input.wav`. Then `speech_to_text()` passes the file to the Whisper model (`base` version), which converts it into written Arabic text.

**2) `llm.py` — Text Processing and Response Generation**
The `generate_response()` function takes the extracted text and sends it to the Cohere model via `ClientV2`, along with a system prompt requesting a concise, clear Arabic response, then returns the reply text.

**3) `tts.py` — Text to Speech**
The `text_to_speech()` function takes the model's text reply and converts it into an `output.mp3` file using gTTS, then `play_audio()` plays it directly for the user.

**4) `main.py` — Linking the Three Stages**
Calls the three functions in order: record → text → response → speech, forming a complete voice-to-voice conversation experience.

##  Uploading the Project to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Voice-to-Voice AI Assistant"
git branch -M main
git remote add origin https://github.com/USERNAME/voice-assistant.git
git push -u origin main
```

>  The `.env` file is automatically excluded from upload (listed in `.gitignore`) so your secret key never appears on GitHub.

##  Suggested Future Development
- Add a simple graphical interface (Streamlit or Gradio) instead of terminal-only operation.
- Support continuous conversation (retaining previous conversation context).
- Replace gTTS with a more natural voice like ElevenLabs or Amazon Polly.
