import asyncio
import websockets
import threading
import yt_dlp

video_download_location = ""

download_queue = []

# Thread dedicated to downloading incoming requests. 
# Loops over queue, downloading requested videos. Sleeps if queue is empty.
async def download_thread():
    while True:
        if len(download_queue) == 0:
            await asyncio.sleep(5)
    
        for video in download_queue:
            download_youtube_video(video)
            download_queue.remove(video)

def download_thread_entry():
    asyncio.run(download_thread())

def download_youtube_video(url, output_path='.'):
    ydl_opts = {
        'outtmpl': f'{video_download_location}{output_path}/%(title)s.%(ext)s',
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            print(f"\nDownloaded: {info_dict.get('title', 'Unknown Title')} \n\n======================\n\n")
    except Exception as e:
        print(f"\n\nAn error occurred: {e} \n======================\n\n")

async def listen(websocket):
    data = await websocket.recv()

    if "youtube" not in data:
        print(f"BAD DATA: {data}")
        return

    print(f'\n\nNew Video Request: {data} \n\n======================\n\n')
    download_queue.append(data)
    # download_youtube_video(data)

async def main():
    tdownload = threading.Thread(target=download_thread_entry, daemon=True)
    tdownload.start()
    async with websockets.serve(listen, "localhost", 8765):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
