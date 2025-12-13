import yt_dlp

URLS = ['https://www.youtube.com/watch?v=FAyKDaXEAgc']

options = {
    'format': 'bestvideo+bestaudio/best',
    'postproccesors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'm4a',
        'preferredquality': 15
    }]
}

with yt_dlp.YoutubeDL(options) as ydl:
    error_code = ydl.download(URLS)
    
    
print(error_code)