// ==========================
// PodText - Main JavaScript
// Version 1.0
// ==========================

// ---------- Global Elements ----------

const loadingOverlay = document.getElementById("loading-overlay");

const audio = document.getElementById("audio-element");
const playPauseBtn = document.getElementById("play-pause-btn");
const progressBar = document.getElementById("progress-bar");
const volumeSlider = document.getElementById("volume-slider");
const currentTime = document.getElementById("current-time");
const duration = document.getElementById("duration");

const downloadBtn = document.getElementById("download-btn");

// ---------- Session Playlist ----------

let playlist = [];
let currentTrack = -1;

// ---------- Initialize ----------

document.addEventListener("DOMContentLoaded", () => {

    const convertBtn = document.getElementById("convert-btn");

    if (convertBtn) {
        convertBtn.addEventListener("click", convertText);
    }

    const fileInput = document.getElementById("file-input");

    if (fileInput) {
        fileInput.addEventListener("change", previewDocument);
    }

    if (downloadBtn) {
        downloadBtn.style.display = "none";
    }

});

// ==========================
// Convert Text
// ==========================

async function convertText() {

    const text = document.getElementById("text-input").value.trim();

    const language = document.getElementById("language").value;

    const file = document.getElementById("file-input").files[0];

    if (text === "" && !file) {

        showToast("Please enter text or upload a file.", "warning");

        return;

    }

    const formData = new FormData();

    formData.append("text", text);

    formData.append("language", language);

    if (file) {

        formData.append("file", file);

    }

    const button = document.getElementById("convert-btn");

    button.disabled = true;

    button.textContent = "Generating Speech...";

    loadingOverlay.classList.add("show");

    try {

        const response = await fetch("/speak", {

            method: "POST",

            body: formData

        });

        const data = await response.json();

        if (data.error) {

            showToast(data.error, "error");

            return;

        }

        // Update document preview with backend metadata

        if (data.document) {

            document.getElementById("doc-size").textContent =
                data.document.size;

            document.getElementById("doc-pages").textContent =
                data.document.pages;

            document.getElementById("doc-words").textContent =
                data.document.words;

            document.getElementById("doc-time").textContent =
                data.document.listening_time;

            document.getElementById("doc-status").textContent =
                "✅ Audio Generated";

        }

        loadPlayer(data);

        showToast("Speech generated successfully!", "success");

    }

    catch (error) {

        console.error(error);

        showToast("Something went wrong.", "error");

    }

    finally {

        button.disabled = false;

        button.textContent = "🎤 Convert to Speech";

        loadingOverlay.classList.remove("show");

    }

}

// ==========================
// Player
// ==========================

function loadPlayer(data) {

    const player = document.getElementById("audio-player");

    player.classList.remove("hidden");

    playlist.push(data);

    currentTrack = playlist.length - 1;

    loadTrack(currentTrack);

}

// ==========================
// Load Track
// ==========================

function loadTrack(index) {

    const track = playlist[index];

    if (!track) return;

    audio.pause();

    audio.src = track.audio_url;

    audio.load();

    progressBar.value = 0;

    currentTime.textContent = "00:00";

    duration.textContent = "00:00";

    playPauseBtn.textContent = "▶";

    document.getElementById("audio-title").textContent =
        `Generated Audio ${index + 1}`;

    document.getElementById("engine-status").textContent =
        `Engine: ${track.engine}${track.note || ""} | Language: ${track.language}`;

    const counter = document.getElementById("track-counter");

    if (counter) {

        counter.textContent =
            `Track ${index + 1} / ${playlist.length}`;

    }

    if (downloadBtn) {

        downloadBtn.href = track.download_url;

        downloadBtn.style.display = "inline-flex";

    }

    // Auto play newly loaded track

    audio.play();

}

// ==========================
// Previous
// ==========================

const prevBtn = document.getElementById("prev-btn");

if (prevBtn) {

    prevBtn.addEventListener("click", () => {

        if (currentTrack > 0) {

            currentTrack--;

            loadTrack(currentTrack);

        }

        else {

            showToast("This is the first track.", "warning");

        }

    });

}

// ==========================
// Next
// ==========================

const nextBtn = document.getElementById("next-btn");

if (nextBtn) {

    nextBtn.addEventListener("click", () => {

        if (currentTrack < playlist.length - 1) {

            currentTrack++;

            loadTrack(currentTrack);

        }

        else {

            showToast("This is the last track.", "warning");

        }

    });

}

// ==========================
// Play / Pause
// ==========================

playPauseBtn.addEventListener("click", () => {

    if (!audio.src) {

        showToast("Generate audio first.", "warning");

        return;

    }

    if (audio.paused) {

        audio.play();

    }

    else {

        audio.pause();

    }

});

audio.addEventListener("play", () => {

    playPauseBtn.textContent = "⏸";

});

audio.addEventListener("pause", () => {

    playPauseBtn.textContent = "▶";

});

// ==========================
// Progress
// ==========================

audio.addEventListener("timeupdate", () => {

    if (!audio.duration) return;

    progressBar.value =

        (audio.currentTime / audio.duration) * 100;

    currentTime.textContent =

        formatTime(audio.currentTime);

});

// ==========================
// Duration
// ==========================

audio.addEventListener("loadedmetadata", () => {

    duration.textContent =

        formatTime(audio.duration);

});

// ==========================
// Seek
// ==========================

progressBar.addEventListener("input", () => {

    if (!audio.duration) return;

    audio.currentTime =

        (progressBar.value / 100) *

        audio.duration;

});

// ==========================
// Volume
// ==========================

volumeSlider.value = 1;

audio.volume = 1;

volumeSlider.addEventListener("input", () => {

    audio.volume = volumeSlider.value;

});

// ==========================
// Playback End
// ==========================

audio.addEventListener("ended", () => {

    playPauseBtn.textContent = "▶";

});

// ==========================
// Format Time
// ==========================

function formatTime(seconds) {

    if (isNaN(seconds)) {

        return "00:00";

    }

    const mins = Math.floor(seconds / 60);

    const secs = Math.floor(seconds % 60);

    return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;

}

// ==========================
// Toast
// ==========================

function showToast(message, type = "success") {

    const container = document.getElementById("toast-container");

    if (!container) return;

    const toast = document.createElement("div");

    toast.className = `toast ${type}`;

    toast.textContent = message;

    container.appendChild(toast);

    requestAnimationFrame(() => {

        toast.classList.add("show");

    });

    setTimeout(() => {

        toast.classList.remove("show");

        setTimeout(() => {

            toast.remove();

        }, 300);

    }, 3000);

}

// ==========================
// Document Preview
// ==========================

function previewDocument() {

    const file = document.getElementById("file-input").files[0];

    if (!file) return;

    document
        .getElementById("document-preview")
        .classList.remove("hidden");

    document.getElementById("doc-name").textContent =
        file.name;

    document.getElementById("doc-size").textContent =
        formatFileSize(file.size);

    document.getElementById("doc-pages").textContent = "--";

    document.getElementById("doc-words").textContent = "--";

    document.getElementById("doc-time").textContent = "--";

    document.getElementById("doc-status").textContent =
        "🟢 Ready to Convert";

    const extension =
        file.name.split(".").pop().toLowerCase();

    switch (extension) {

        case "pdf":

            document.getElementById("doc-type").textContent =
                "PDF Document";

            break;

        case "docx":

            document.getElementById("doc-type").textContent =
                "Word Document";

            break;

        case "txt":

            document.getElementById("doc-type").textContent =
                "Text File";

            break;

        default:

            document.getElementById("doc-type").textContent =
                "Document";

    }

}

// ==========================
// Format File Size
// ==========================

function formatFileSize(bytes) {

    if (bytes < 1024)

        return bytes + " B";

    if (bytes < 1024 * 1024)

        return (bytes / 1024).toFixed(1) + " KB";

    return (bytes / (1024 * 1024)).toFixed(2) + " MB";

}