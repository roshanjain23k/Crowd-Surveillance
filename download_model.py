import urllib.request

url = "https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8x.pt"

urllib.request.urlretrieve(

    url,

    "yolov8x.pt"

)

print("Model downloaded")