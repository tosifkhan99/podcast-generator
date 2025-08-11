import os
import yt_dlp

def download_youtube_video():
    video_url = "https://www.youtube.com/watch?v=u7kdVe8q5zs"
    output_path = os.path.join("video", "background.mp4")

    os.makedirs("video", exist_ok=True)

    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': output_path,
        'quiet': True,
    }

    print(f"Downloading video from {video_url}...")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])
    print(f"Video downloaded and saved to {output_path}")


if __name__ == "__main__":
    download_youtube_video()
