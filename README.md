# AI Voice Transcriber

A simple, clean, and aesthetic command-line tool to transcribe audio from local files or video links into plain text or subtitle files using OpenAI's Whisper model.

![Project Demo](https://i.imgur.com/your-demo-image.gif) <!-- You can replace this with a GIF of your tool in action -->

## ✨ Features

-   **Multiple Input Sources**:
    -   📁 Upload and transcribe local audio/video files (`.mp3`, `.mp4`, `.wav`, `.m4a`, etc.).
    -   🌐 Paste a link to a video from platforms like YouTube, Instagram, etc., and transcribe it directly.
-   **Flexible Output Formats**:
    -   💾 Save the transcription as a plain `.txt` file.
    -   📝 Generate and save subtitles in `.srt` format with accurate timestamps.
-   **Performance**:
    -   🚀 Automatically uses GPU (CUDA) for faster transcription if a compatible NVIDIA GPU is detected. Falls back to CPU otherwise.
-   **User-Friendly Interface**:
    -   🎨 A clean, colored, and interactive command-line interface.
    -   🗑 Option to automatically delete downloaded video files after transcription to save space.

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:

1.  **Python 3.7+**: You can download it from [python.org](https://www.python.org/downloads/).
2.  **FFmpeg**: The Whisper model requires FFmpeg to be installed on your system.
    -   **Windows**: Download the latest build from [here](https://www.gyan.dev/ffmpeg/builds/). Extract the files and add the `bin` folder to your system's PATH environment variable.
    -   **macOS**: `brew install ffmpeg`
    -   **Linux**: `sudo apt update && sudo apt install ffmpeg`

## ⚙️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/VoiceTranscriber.git
    cd VoiceTranscriber
    ```

2.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: This will install `torch` with CUDA support if available on your system.*

## 🚀 How to Use

1.  **Run the main script from your terminal:**
    ```bash
    python main.py
    ```

2.  **Choose an input method:**
    -   Select `1` to open a file dialog and choose a local audio or video file.
    -   Select `2` to paste a video link from the web.

3.  **Wait for the transcription to complete.** A preview of the first 500 characters will be displayed.

4.  **Choose how to save the output:**
    -   Select `1` to save the full transcription as `transcription.txt`.
    -   Select `2` to save the subtitles as `subtitles.srt`.
    -   Select `3` to skip saving and start over.

5.  **Follow the on-screen prompts** to transcribe another file or exit the program.

## 📦 Dependencies

This project relies on the following excellent libraries:

-   [openai-whisper](https://github.com/openai/whisper): For the core transcription engine.
-   [yt-dlp](https://github.com/yt-dlp/yt-dlp): To download video content from web links.
-   [torch](https://pytorch.org/): For deep learning and GPU acceleration.
-   [srt](https://pypi.org/project/srt/): To generate SRT subtitle files.
-   [colorama](https://pypi.org/project/colorama/): For adding colors to the terminal output.
-   [pyfiglet](https://pypi.org/project/pyfiglet/): For creating the ASCII banner.

---

Made with ❤️ by Aditya
