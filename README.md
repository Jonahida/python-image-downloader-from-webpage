# python-image-downloader-from-webpage

A simple Python web scraper that extracts all `<img>` elements from a webpage and downloads the images locally.

The script uses **Requests** to fetch the webpage content and **BeautifulSoup** to parse the HTML and find image URLs. It supports both absolute and relative image paths by converting them into valid URLs before downloading.

## Features

- Download all images from a webpage
- Parse HTML using BeautifulSoup
- Handle relative image URLs
- Create an output directory automatically
- Stream image downloads to avoid loading large files into memory
- Generate default filenames when an image URL has no filename

## Requirements

- Python 3.x
- Requests
- BeautifulSoup4

Install dependencies:

```bash
pip install -r requirements.txt
```

## `requirements.txt:`
```bash
requests
beautifulsoup4
```

## Usage

Configure the URL and output folder in the script:

```bash
BASE_URL = "https://example.com/"
OUTPUT_DIR = "downloaded_images"
```

Run:

```bash
python image_downloader.py
```

The downloaded images will be stored in:

```bash
downloaded_images/
```

## Example

For a webpage containing:

```
<img src="/images/photo.jpg">
<img src="https://example.com/logo.png">
```

The script will download:

```
downloaded_images/
├── photo.jpg
└── logo.png
```

## How it works
1. Fetches the webpage HTML using Requests
2. Parses the HTML document with BeautifulSoup
3. Finds all `<img>` tags
4. Extracts image URLs
5. Converts relative URLs into absolute URLs
6. Downloads each image into the output directory

## License
MIT License




