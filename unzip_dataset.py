import zipfile

zip_path = "datasets/shanghaitech-with-people-density-map.zip"

extract_path = "datasets/shanghaitech"

with zipfile.ZipFile(zip_path, 'r') as zip_ref:

    zip_ref.extractall(extract_path)

print("Extraction complete")