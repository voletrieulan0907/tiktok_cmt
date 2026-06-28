import yt_dlp
import os

DOWNLOAD_DIR = "downloads/raw"

def download_tiktok(url):
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    
    ydl_opts = {
        'outtmpl': f'{DOWNLOAD_DIR}/%(id)s.%(ext)s',
        'format': 'mp4',
        'quiet': False
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get('title', '')
        video_id = info.get('id', '')
        filename = f"{DOWNLOAD_DIR}/{video_id}.mp4"
        return filename, title

# if __name__ == "__main__":
#     url = "https://www.tiktok.com/@_ebenhy.14/video/7654596536411671829"
#     path, title = download_tiktok(url)
#     print(f"✅ Đã tải: {path}")
#     print(f"📝 Title: {title}")