import os

os.makedirs("datasets", exist_ok=True)

print("Downloading dataset...")

command = (

    r'"C:\Users\rosha\AppData\Local\Packages\PythonSoftwareFoundation.'
    r'Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311'
    r'\Scripts\kaggle.exe" '

    r'datasets download -d '

    r'tthien/shanghaitech-with-people-density-map '

    r'-p datasets'

)

os.system(command)

print("Download complete")