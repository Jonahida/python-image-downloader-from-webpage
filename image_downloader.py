import os
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


HTML_FILE = "page.html"          # Your HTML file
# Example => BASE_URL = "https://unsplash.com/" # Needed if the HTML contains relative URLs
BASE_URL = "/" # Needed if the HTML contains relative URLs
OUTPUT_DIR = "downloaded_images"


os.makedirs(OUTPUT_DIR, exist_ok=True)


# Read HTML
#with open(HTML_FILE, "r", encoding="utf-8") as f:
#    html = f.read()


response = requests.get(BASE_URL)
html = response.text

# Parse HTML
soup = BeautifulSoup(html, "html.parser")

# Find all images
images = soup.find_all("img")

print(f"Found {len(images)} images")

for i, img in enumerate(images, start=1):
    src = img.get("src")

    if not src:
        continue

    # Convert relative URLs to absolute URLs
    url = urljoin(BASE_URL, src)

    try:
        response = requests.get(url, stream=True, timeout=15)
        response.raise_for_status()

        # Extract filename
        filename = os.path.basename(urlparse(url).path)

        if not filename:
            filename = f"image_{i}.jpg"

        filepath = os.path.join(OUTPUT_DIR, filename)

        with open(filepath, "wb") as f:
            for chunk in response.iter_content(8192):
                f.write(chunk)

        print(f"Downloaded: {filename}")

    except Exception as e:
        print(f"Failed to download {url}")
        print(e)
