from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import uuid
import math
import PyPDF2
import docx
import pyttsx3

from gtts import gTTS
from deep_translator import GoogleTranslator


# ==========================================================
# Flask Configuration
# ==========================================================

app = Flask(__name__)

AUDIO_FOLDER = os.path.join("static", "output")
os.makedirs(AUDIO_FOLDER, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

ALLOWED_EXTENSIONS = {
    ".txt",
    ".pdf",
    ".docx"
}


# ==========================================================
# Language & Voice Configuration
# ==========================================================

LANG_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te"
}

VOICE_GENDERS = [
    "default",
    "male",
    "female"
]


# ==========================================================
# Helper Functions
# ==========================================================

def allowed_file(filename):
    return os.path.splitext(filename.lower())[1] in ALLOWED_EXTENSIONS


def estimate_listening_time(word_count):
    """
    Estimate listening time assuming
    average speech speed = 150 words/minute.
    """
    if word_count == 0:
        return "0 min"

    minutes = math.ceil(word_count / 150)

    if minutes == 1:
        return "1 min"

    return f"{minutes} mins"


def extract_text_from_file(file_storage):
    """
    Extract text and metadata from uploaded files.

    Returns:
        text
        metadata(dict)
    """

    filename = file_storage.filename.lower()
    extension = os.path.splitext(filename)[1]

    metadata = {
        "type": extension.replace(".", "").upper(),
        "pages": 1,
        "words": 0,
        "size": "0 KB",
        "listening_time": "0 min"
    }

    try:

        file_storage.seek(0, os.SEEK_END)
        file_size = file_storage.tell()
        file_storage.seek(0)

        metadata["size"] = f"{round(file_size / 1024, 2)} KB"

        # ---------------- TXT ----------------

        if extension == ".txt":

            text = file_storage.read().decode("utf-8")

        # ---------------- PDF ----------------

        elif extension == ".pdf":

            pdf_reader = PyPDF2.PdfReader(file_storage)

            metadata["pages"] = len(pdf_reader.pages)

            text = ""

            for page in pdf_reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"

        # ---------------- DOCX ----------------

        elif extension == ".docx":

            temp_path = f"temp_{uuid.uuid4().hex}.docx"

            try:
                file_storage.save(temp_path)

                document = docx.Document(temp_path)

                metadata["pages"] = 1

                text = "\n".join(
                    para.text
                    for para in document.paragraphs
                )

            finally:

                if os.path.exists(temp_path):
                    os.remove(temp_path)

        else:
            return None, None

        word_count = len(text.split())

        metadata["words"] = word_count
        metadata["listening_time"] = estimate_listening_time(word_count)

        return text, metadata

    except Exception:
        return None, None


def translate_text(text, target_lang):
    """
    Translate text.

    Falls back to original text if translation fails.
    """

    try:
        return GoogleTranslator(
            source="auto",
            target=target_lang
        ).translate(text)

    except Exception:
        return text


def offline_text_to_speech(text, lang_code, voice_gender):

    engine = pyttsx3.init()

    voices = engine.getProperty("voices")

    selected_voice = None

    for voice in voices:

        voice_id = voice.id.lower()

        if (
            lang_code in voice_id
            or lang_code in str(getattr(voice, "languages", [])).lower()
        ):

            if (
                voice_gender == "default"
                or voice_gender in voice_id
            ):

                selected_voice = voice.id
                break

    if selected_voice:
        engine.setProperty("voice", selected_voice)
    else:
        engine.setProperty("voice", voices[0].id)

    audio_filename = f"{uuid.uuid4().hex}.mp3"

    output_path = os.path.join(
        AUDIO_FOLDER,
        audio_filename
    )

    engine.save_to_file(text, output_path)
    engine.runAndWait()

    return audio_filename


def online_text_to_speech(text, lang_code):

    audio_filename = f"{uuid.uuid4().hex}.mp3"

    output_path = os.path.join(
        AUDIO_FOLDER,
        audio_filename
    )

    tts = gTTS(
        text=text,
        lang=lang_code,
        slow=False
    )

    tts.save(output_path)

    return audio_filename


# ==========================================================
# Routes
# ==========================================================

@app.route("/")
def index():

    return render_template(
        "index.html",
        languages=list(LANG_CODES.keys()),
        genders=VOICE_GENDERS
    )


@app.route("/speak", methods=["POST"])
def speak():

    text = request.form.get("text", "")
    file = request.files.get("file")

    language = request.form.get(
        "language",
        "English"
    )

    voice_gender = request.form.get(
        "gender",
        "default"
    )

    lang_code = LANG_CODES.get(
        language,
        "en"
    )

    document_info = None

    # ======================================================
    # File Upload
    # ======================================================

    if file and file.filename:

        if not allowed_file(file.filename):

            return jsonify({
                "error": "Unsupported file type."
            }), 400

        file.seek(0, os.SEEK_END)

        if file.tell() > MAX_FILE_SIZE:

            return jsonify({
                "error": "File size exceeds 10 MB."
            }), 400

        file.seek(0)

        content, metadata = extract_text_from_file(file)

        if not content:

            return jsonify({
                "error": "Unable to read uploaded document."
            }), 400

        text = content
        document_info = metadata

    # ======================================================
    # Validate Text
    # ======================================================

    if not text.strip():

        return jsonify({
            "error": "No text provided."
        }), 400

    # ======================================================
    # Translation
    # ======================================================

    translated_text = translate_text(
        text,
        lang_code
    )

    # ======================================================
    # Speech Generation
    # ======================================================

    try:

        if lang_code == "en":

            audio_filename = offline_text_to_speech(
                translated_text,
                lang_code,
                voice_gender
            )

            engine = "Offline"

            note = " (Offline Mode)"

        else:

            audio_filename = online_text_to_speech(
                translated_text,
                lang_code
            )

            engine = "Online"

            note = ""

    except Exception:

        audio_filename = offline_text_to_speech(
            translated_text,
            lang_code,
            voice_gender
        )

        engine = "Offline"

        note = " (Offline Mode)"

    audio_url = f"/download/{audio_filename}"

    return jsonify({

        "success": True,

        "audio_url": audio_url,

        "download_url": audio_url,

        "translated_text": translated_text,

        "engine": engine,

        "language": language,

        "filename": audio_filename,

        "note": note,

        "document": document_info

    })


@app.route("/download/<filename>")
def download_audio(filename):

    return send_from_directory(
        AUDIO_FOLDER,
        filename,
        as_attachment=True
    )


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)