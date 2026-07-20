# 🎧 PodText

**PodText** is a Hybrid Text-to-Speech (TTS) web application built with **Flask** that converts text and documents into natural-sounding speech. It supports direct text input, document uploads, multilingual translation, and hybrid speech synthesis using both offline and online TTS engines.

---

## 📌 Overview

PodText provides an intuitive platform for converting written content into audio. Users can either type text directly or upload supported document formats such as TXT, PDF, and DOCX. The application intelligently selects the appropriate speech engine based on the selected language, ensuring efficient and reliable audio generation.

---

## ✨ Features

- 📝 Convert typed text into speech
- 📂 Upload and process TXT, PDF, and DOCX files
- 🌍 Multilingual translation before speech generation
- 🔊 Hybrid Text-to-Speech Engine
  - Offline Speech (pyttsx3) for English
  - Online Speech (gTTS) for other supported languages
  - Automatic fallback mechanism
- 🎵 Floating Audio Player
- ⏮ Previous / Next playlist navigation
- 📥 Download generated audio files
- 📄 Document Preview
- 📊 Document statistics
  - File Size
  - Page Count
  - Word Count
  - Estimated Listening Time
- 🔔 Toast Notifications
- ⏳ Loading Overlay
- 📱 Responsive User Interface

---

## 🏗️ Project Architecture

```
PodText
│
├── app.py
│
├── static
│   ├── css
│   │   └── style.css
│   │
│   ├── js
│   │   └── main.js
│   │
│   └── audio
│
├── templates
│   ├── index.html
│   ├── layout.html
│   └── components
│       ├── navbar.html
│       ├── hero.html
│       ├── converter.html
│       ├── player.html
│       ├── document_preview.html
│       └── loading.html
│
├── uploads
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Technologies Used

### Backend

- Python
- Flask

### Frontend

- HTML5
- CSS3
- JavaScript

### Libraries

- pyttsx3
- gTTS
- PyPDF2
- python-docx
- deep-translator
- Requests

---

## 📂 Supported File Formats

| Format | Supported |
|---------|-----------|
| TXT | ✅ |
| PDF | ✅ |
| DOCX | ✅ |

---

## 🌐 Supported Languages

PodText supports multiple languages through Google Translator and Google Text-to-Speech.

Examples include:

- English
- Hindi
- Telugu
- Tamil
- Kannada
- Malayalam
- Bengali
- Marathi
- Gujarati
- Punjabi

*(Additional languages can be supported depending on the translation and TTS services.)*

---

## ⚡ Hybrid Speech Engine

### Offline Engine

- pyttsx3
- Used for English speech generation
- Fast
- Works without Internet

### Online Engine

- Google Text-to-Speech (gTTS)
- Used for multilingual speech
- Natural voice quality
- Requires Internet connection

### Automatic Fallback

If the online engine is unavailable, PodText automatically switches to the offline engine whenever possible.

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/podtext.git
```

### 2. Navigate to the project directory

```bash
cd podtext
```

### 3. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

The application will be available at

```
http://127.0.0.1:5000
```

---

## 📋 Usage

1. Launch the application.
2. Enter text or upload a supported document.
3. Select the desired language.
4. Click **Generate Audio**.
5. Listen using the built-in audio player.
6. Download the generated audio if required.

---

## 📊 Functional Modules

### Text Processing

- Text input
- Document extraction
- Language selection

### Translation Module

- Automatic language translation
- Google Translator integration

### Speech Generation

- Offline speech synthesis
- Online speech synthesis
- Automatic engine selection

### Document Analysis

- File metadata
- Word count
- Page count
- Listening time estimation

### Audio Player

- Play / Pause
- Previous Track
- Next Track
- Progress Bar
- Volume Control
- Download Audio

---

## 📸 User Interface

The interface consists of:

- Navigation Bar
- Hero Section
- Text Converter
- File Upload
- Document Preview
- Floating Audio Player
- Loading Screen
- Toast Notifications

---

## 🔒 Error Handling

The application includes validation for:

- Empty text input
- Unsupported file formats
- Missing uploads
- Translation failures
- Speech generation failures
- Invalid requests

---

## 📈 Future Enhancements

- Multiple voice selection
- Speech speed adjustment
- User authentication
- Audio history
- Cloud storage integration
- OCR for image-based PDFs
- Batch document processing
- Dark/Light theme switch
- REST API support

---

## 🧪 Testing

The application has been tested for:

- Text-to-Speech conversion
- TXT upload
- PDF upload
- DOCX upload
- Translation
- Hybrid speech engine
- Audio playback
- File download
- Responsive interface

---

## 📄 Requirements

```
Flask>=2.0,<3.0
PyPDF2>=3.0
python-docx>=0.8.11
pyttsx3>=2.90
gTTS>=2.2
deep-translator>=1.11.4
requests>=2.28
```

---

## 👨‍💻 Developer

**Anvesh Kumar Anthati**

Bachelor of Technology (Data Science)

---

## 📜 License

This project is developed for educational and learning purposes.

---

# ⭐ PodText Version 1.0

**Transform Text into Speech — Anytime, Anywhere.**