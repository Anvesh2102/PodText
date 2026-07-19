from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import uuid
import PyPDF2
import docx
import pyttsx3
from gtts import gTTS
from deep_translator import GoogleTranslator

app = Flask(__name__)
AUDIO_FOLDER = os.path.join('static', 'output')
os.makedirs(AUDIO_FOLDER, exist_ok=True)

LANG_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te"
}

VOICE_GENDERS = ["default", "male", "female"]

def extract_text_from_file(file_storage):
    filename = file_storage.filename.lower()
    if filename.endswith('.txt'):
        try:
            return file_storage.read().decode('utf-8')
        except Exception:
            return None
    elif filename.endswith('.pdf'):
        try:
            pdf_reader = PyPDF2.PdfReader(file_storage)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception:
            return None
    elif filename.endswith('.docx'):
        try:
            temp_path = f"temp_{uuid.uuid4().hex}.docx"
            file_storage.save(temp_path)
            doc = docx.Document(temp_path)
            text = "\n".join([para.text for para in doc.paragraphs])
            os.remove(temp_path)
            return text
        except Exception:
            return None
    return None

def translate_text(text, target_lang):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except:
        return text  # safe fallback WITHOUT error print

def offline_text_to_speech(text, lang_code, voice_gender):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    selected_voice = None
    for voice in voices:
        if lang_code in voice.id.lower() or lang_code in getattr(voice, 'languages', []):
            if voice_gender in voice.id.lower() or voice_gender == "default":
                selected_voice = voice.id
                break
    engine.setProperty('voice', selected_voice if selected_voice else voices[0].id)

    audio_filename = f"{uuid.uuid4().hex}.mp3"
    engine.save_to_file(text, os.path.join(AUDIO_FOLDER, audio_filename))
    engine.runAndWait()
    return audio_filename

def online_text_to_speech(text, lang_code):
    audio_filename = f"{uuid.uuid4().hex}.mp3"
    tts = gTTS(text=text, lang=lang_code, slow=False)
    tts.save(os.path.join(AUDIO_FOLDER, audio_filename))
    return audio_filename

@app.route('/')
def index():
    return render_template('index.html', languages=list(LANG_CODES.keys()), genders=VOICE_GENDERS)

@app.route('/speak', methods=['POST'])
def speak():
    text = request.form.get('text', '')
    file = request.files.get('file')
    language = request.form.get('language', 'English')
    voice_gender = request.form.get('gender', 'default')
    lang_code = LANG_CODES.get(language, 'en')

    if file:
        content = extract_text_from_file(file)
        if not content:
            return jsonify({'error': 'Unsupported or unreadable file format.'}), 400
        text = content

    if not text.strip():
        return jsonify({'error': 'No text provided.'}), 400

    translated_text = translate_text(text, lang_code)

    try:
        if lang_code == "en":
            audio_filename = offline_text_to_speech(translated_text, lang_code, voice_gender)
            note = " (Offline Mode)"
        else:
            audio_filename = online_text_to_speech(translated_text, lang_code)
            note = ""
    except:
        audio_filename = offline_text_to_speech(translated_text, lang_code, voice_gender)
        note = " (Offline Mode)"

    audio_url = f"/download/{audio_filename}"
    return jsonify({'audio_url': audio_url, 'download_url': audio_url, 'note': note, 'translated_text': translated_text})

@app.route('/download/<filename>')
def download_audio(filename):
    return send_from_directory(AUDIO_FOLDER, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
