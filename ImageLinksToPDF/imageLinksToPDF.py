import img2pdf
import json
import requests
from io import BytesIO

# Path to your images
links = json.load(open("input.json"))

print(f"Downloading {len(links)} images...")

image_data = []
for i, link in enumerate(links):
    print(f"Downloading {i+1}/{len(links)}: {link}")
    try:
        response = requests.get(link)
        response.raise_for_status()
        image_data.append(response.content)
    except Exception as e:
        print(f"Failed to download {link}: {e}")

if image_data:
    print("Converting to PDF...")
    with open("output.pdf", "wb") as f:
        f.write(img2pdf.convert(image_data))
    print("Successfully created output.pdf")
else:
    print("No images were downloaded.")