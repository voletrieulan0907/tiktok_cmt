# from modules.ai_generaawdtor
# from modules.video_extractor import get
from modules.download import download_tiktok





class main:
    def __init__(self):
        with open(r"config/config.json", "r") as f: # load config groq AI
            self.config = json.load(f)

        self.downloader = download_tiktok # goi file download video

    def run(self, url):
        path_video_download, title_video = download_tiktok(url) #download video tra ve path video 

        
