#main.py

import os
from colorama import Fore, init
import pyfiglet
from transcriber import transcribe_audio
import tkinter as tk
from tkinter import filedialog
import yt_dlp

init(autoreset=True)

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    ascii_banner = pyfiglet.figlet_format("AI Transcriber")
    print(Fore.CYAN + ascii_banner)
    print(Fore.LIGHTWHITE_EX + "Made by Aditya | Simple. Clean. Aesthetic.\n")

def browse_file():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)  # ✅ Forces dialog to front
    file_path = filedialog.askopenfilename(
        title="Select your audio or video file",
        filetypes=[("Audio/Video Files", "*.mp3 *.mp4 *.wav *.m4a *.mov *.avi"), ("All files", "*.*")]
    )
    root.destroy()  # ✅ Close hidden window properly
    return file_path


import time

def download_video_from_link(url):
    """Download video from link and return unique file path."""
    print(Fore.LIGHTCYAN_EX + "\n🌐 Downloading video from link... Please wait...\n")

    # Generate a unique filename using timestamp
    filename = f"downloaded_{int(time.time())}.mp4"
    output_path = os.path.join(PROJECT_DIR, filename)

    ydl_opts = {
        'outtmpl': output_path,
        'quiet': True,
        'format': 'mp4',
        'noplaylist': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(Fore.GREEN + "✅ Video downloaded successfully!\n")
        return output_path
    except Exception as e:
        print(Fore.RED + f"❌ Error downloading video: {e}")
        return None


def main():
    while True:
        clear_screen()
        print_header()

        print(Fore.YELLOW + "🎧 Choose input method:\n")
        print("1. 📁 Upload from your device")
        print("2. 🌐 Paste a video link (Instagram / YouTube / etc.)")
        print("3. ❌ Exit")
        choice = input(Fore.LIGHTWHITE_EX + "\nEnter your choice [1/2/3]: ").strip()

        if choice == "1":
            file_path = browse_file()
            if not file_path:
                print(Fore.RED + "❌ No file selected. Returning to main menu.")
                continue

        elif choice == "2":
            link = input(Fore.YELLOW + "\n🔗 Paste the video link: ").strip()
            if not link:
                print(Fore.RED + "❌ No link provided.")
                continue
            file_path = download_video_from_link(link)
            if not file_path:
                continue

        elif choice == "3":
            print(Fore.LIGHTWHITE_EX + "\n👋 Exiting. Have a great day, Aditya!")
            break

        else:
            print(Fore.RED + "❌ Invalid choice.")
            continue

        print(Fore.LIGHTWHITE_EX + f"📄 Selected File: {file_path}\n")
        print(Fore.LIGHTCYAN_EX + "🔍 Transcribing... Please wait...\n")

        output_text, srt_output = transcribe_audio(file_path)

        print(Fore.GREEN + "✅ Transcription complete!\n")
        print(Fore.LIGHTWHITE_EX + output_text[:500] + ("..." if len(output_text) > 500 else ""))

        print(Fore.YELLOW + "\n💾 Choose format to save:")
        print("1. TXT (Plain Text)")
        print("2. SRT (Subtitles with timestamps)")
        print("3. Don't save, upload another file")
        save_choice = input(Fore.LIGHTWHITE_EX + "\nEnter choice [1/2/3]: ").strip()

        if save_choice == "1":
            save_path = os.path.join(PROJECT_DIR, "transcription.txt")
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(output_text)
            print(Fore.GREEN + f"✅ Saved as '{save_path}'.")
        elif save_choice == "2":
            save_path = os.path.join(PROJECT_DIR, "subtitles.srt")
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(srt_output)
            print(Fore.GREEN + f"✅ Saved as '{save_path}'.")
        elif save_choice == "3":
            print(Fore.CYAN + "\n🔁 Returning to main menu...\n")
            continue
        else:
            print(Fore.RED + "❌ Invalid choice. Returning to main menu...")
            continue

        # Ask to delete file if it was downloaded
        if choice == "2" and file_path:
            delete_choice = input(Fore.YELLOW + "\n🗑 Do you want to delete the downloaded video file? (y/n): ").lower().strip()
            if delete_choice == "y":
                try:
                    os.remove(file_path)
                    print(Fore.GREEN + "✅ Downloaded video deleted successfully.")
                except Exception as e:
                    print(Fore.RED + f"❌ Failed to delete file: {e}")

        again = input(Fore.YELLOW + "\n📂 Do you want to transcribe another file? (y/n): ").lower().strip()
        if again != "y":
            print(Fore.LIGHTWHITE_EX + "\n👋 Exiting. Have a great day, Aditya!")
            break

if __name__ == "__main__":
    main()