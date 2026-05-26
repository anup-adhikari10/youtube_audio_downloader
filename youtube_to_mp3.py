import yt_dlp


def download_audio(youtube_url, output_folder="."):

    ydl_opts = {
        'format': 'bestaudio/best',  # Download the best audio quality available
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',  # Save as: Folder/Video_Title.extension
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',  # Convert to MP3
            'preferredquality': '192',  # Audio quality (192 kbps is standard high quality)
        }],
        'quiet': False,  # Set to True if you don't want to see the download progress in the terminal
        'no_warnings': True
    }

    print(f"Starting download for: {youtube_url}")
    print("Please wait...")

    try:

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([youtube_url])
        print("\nSuccess! Audio downloaded and converted to MP3.")

    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Note: Make sure FFmpeg is installed and added to your system PATH.")


# --- Execution ---
if __name__ == "__main__":

    video_link = "https://www.youtube.com/......"

    # You can specify a different folder path if you want, e.g., "downloads/"
    download_audio(video_link)