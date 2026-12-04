# Voicy 🎙️

**An open-source voice-powered assistant for natural language interaction.**

Voicy is an open-source project focused on making everyday digital interactions easier through voice. It aims to bridge the gap between natural human speech and application-level actions.

The project is being developed as a collection of modular voice-powered tools, starting with **SongSense**, a voice-based song identification engine.

## 🚀 Modules

### SongSense — Voice-Based Song Identification Engine

SongSense identifies songs from natural language input using speech recognition and intelligent song matching.

**Current features**
- Song identification from text input.
- English speech recognition using OpenAI Whisper.
- Song matching using similarity scoring.
- Confidence-based selection.
- Automatic selection when the match is sufficiently confident.
- Support for song titles, artists and aliases.

**Planned features**
- Malayalam and Manglish speech recognition.
- Phonetic and transliteration-based song matching.
- Spotify Web API integration.
- Voice-controlled playlist management.
- Background voice activation.

## 🛠️ Technology Stack

- **Language:** Python
- **Speech Recognition:** OpenAI Whisper
- **Matching:** Fuzzy matching and similarity scoring
- **Testing:** Pytest
- **Future Integration:** Spotify Web API

## 📁 Project Structure

```text
voicy/
│
├── song-identification-engine/
│   ├── app/
│   ├── tests/
│   ├── README.md
│   └── requirements.txt
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
└── .gitignore
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.11
- Git

### Installation

```bash
git clone https://github.com/Steve087/voicy.git
cd voicy/song-identification-engine
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Run SongSense

```bash
python -m app.main
```

### Run Tests

```bash
pytest
```

## 🗺️ Roadmap

- [x] Initial song identification engine
- [x] Similarity-based song matching
- [x] Confidence evaluation
- [x] English speech recognition
- [ ] Malayalam and Manglish support
- [ ] Improved phonetic matching
- [ ] Spotify integration
- [ ] Playlist management through voice commands
- [ ] Background voice activation

## 🤝 Contributing

Contributions are welcome!

Whether you want to improve speech recognition, develop matching algorithms, fix bugs or introduce new voice-powered modules, contributions are encouraged.

Please check [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

## 📄 License

This project is intended to be released under the MIT License.

---

**Built with Python and a vision for more natural human-computer interaction.**