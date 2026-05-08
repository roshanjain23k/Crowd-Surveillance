import os
from icrawler.builtin import BingImageCrawler


# =========================
# CREATE FOLDERS
# =========================

folders = [

    "images/traffic",
    "images/crowd",
    "images/station",
    "images/night",
    "images/market"

]

for folder in folders:

    os.makedirs(folder, exist_ok=True)


# =========================
# DOWNLOAD FUNCTION
# =========================

def download_images(keyword, folder, limit):

    crawler = BingImageCrawler(

        downloader_threads=4,

        storage={
            'root_dir': folder
        }

    )

    crawler.crawl(

        keyword=keyword,

        max_num=limit

    )


# =========================
# INDIAN TRAFFIC
# =========================

download_images(

    "Indian traffic CCTV",

    "images/traffic",

    30

)

# =========================
# CROWD SCENES
# =========================

download_images(

    "Indian crowded street",

    "images/crowd",

    30

)

# =========================
# RAILWAY STATION
# =========================

download_images(

    "Indian railway station crowd",

    "images/station",

    20

)

# =========================
# NIGHT TRAFFIC
# =========================

download_images(

    "Indian road night traffic",

    "images/night",

    20

)

# =========================
# MARKET CONGESTION
# =========================

download_images(

    "Indian market congestion",

    "images/market",

    20

)

print("Dataset collection completed")