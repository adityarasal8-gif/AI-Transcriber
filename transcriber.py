import whisper
import torch
import srt
import datetime

# Use GPU if available, otherwise CPU
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load Whisper model (you can change to "base", "small", "medium", "large")
model = whisper.load_model("small", device=device)

def transcribe_audio(file_path):
    """
    Transcribe audio/video file and return:
    -> plain text
    -> srt subtitle text
    """

    result = model.transcribe(file_path, language="en")

    # Plain text transcript
    text = result["text"].strip()

    # Generate SRT subtitles
    subtitles = []
    for i, segment in enumerate(result["segments"], start=1):
        start = datetime.timedelta(seconds=segment["start"])
        end = datetime.timedelta(seconds=segment["end"])
        content = segment["text"].strip()
        subtitles.append(
            srt.Subtitle(index=i, start=start, end=end, content=content)
        )

    srt_output = srt.compose(subtitles)

    return text, srt_output

