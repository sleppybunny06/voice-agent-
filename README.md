# Voice Agent Project

A comprehensive AI-powered voice assistant with face recognition, automation capabilities, and chatbot functionality.

## Features

- 🎤 **Voice Assistant**: AI-powered conversational chatbot using Groq API
- 🔐 **Face Recognition**: Secure authentication using OpenCV
- 🤖 **Automation**: Control applications, search web, play YouTube videos
- 🖼️ **Image Generation**: Generate images using Hugging Face Stable Diffusion
- 🔊 **Text-to-Speech**: Natural voice responses using pyttsx3

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Edit the `.env` file and add your API keys:

```env
Username=YourName
Assistantname=JARVIS
GroqAPIKey=your_actual_groq_api_key
HuggingFaceAPIKey=your_actual_huggingface_api_key
```

### 3. Set Up Face Recognition (Optional)

1. Run `samples.py` to capture face samples:
   ```bash
   python samples.py
   ```

2. Train the face recognition model:
   ```bash
   python trainer.py
   ```

### 4. Run the Voice Agent

```bash
python main.py
```

## Usage

### Automation Commands

- `open [app_name]` - Open applications
- `close [app_name]` - Close applications
- `play [song/video]` - Play on YouTube
- `google search [query]` - Search on Google
- `youtube search [query]` - Search on YouTube
- `content [topic]` - Generate content using AI
- `system [command]` - System commands (mute, volume, battery)

### Chat Commands

Simply type any question or statement for general conversation with the AI assistant.

## File Structure

```
voice agent/
├── Backend/
│   ├── TextToSpeech.py      # Text-to-speech functionality
│   └── facelock/            # Face recognition files
├── Data/                    # Generated content and images
├── Frontend/
│   └── Files/               # Frontend data files
├── Automation.py            # Automation functions
├── Chatbot.py              # AI chatbot functionality
├── ImageGeneration.py      # Image generation using AI
├── recognize.py            # Face recognition
├── samples.py              # Face sample collection
├── trainer.py              # Face recognition training
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
└── .env                    # Environment variables
```

## API Keys Required

1. **Groq API Key**: Get from [Groq Console](https://console.groq.com/)
2. **Hugging Face API Key**: Get from [Hugging Face](https://huggingface.co/settings/tokens)

## Troubleshooting

1. **Import Errors**: Make sure all dependencies are installed
2. **API Errors**: Verify your API keys are correct and have sufficient credits
3. **Camera Issues**: Ensure your webcam is connected and not used by other applications
4. **Audio Issues**: Check your system audio settings and microphone permissions

## Contributing

Feel free to contribute to this project by submitting issues or pull requests.

## License

This project is open source and available under the MIT License.