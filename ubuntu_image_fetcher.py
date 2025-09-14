import os
import requests
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_image_content(response):
    content_type = response.headers.get("Content-Type", "")
    return "image" in content_type.lower()

def file_exists_and_same(url, save_dir):
    filename = get_filename_from_url(url)
    filepath = os.path.join(save_dir, filename)

    if not os.path.exists(filepath):
        return False

    # Check if the file has the same content by comparing hashes
    try:
        existing_hash = hashlib.md5(open(filepath, 'rb').read()).hexdigest()
        response_hash = hashlib.md5(requests.get(url, timeout=10).content).hexdigest()
        return existing_hash == response_hash
    except Exception:
        return False

def fetch_image(url, save_dir="Fetched_Images"):
    try:
        os.makedirs(save_dir, exist_ok=True)

        if file_exists_and_same(url, save_dir):
            print(f"⚠ Image already exists and is identical: {get_filename_from_url(url)}")
            return

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        if not is_image_content(response):
            print(f"✗ Skipped: The URL does not point to an image → {url}")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Enter image URL(s) (separated by commas if more than one):\n").strip().split(',')

    print("\n🔄 Starting image fetch...\n")

    for url in urls:
        clean_url = url.strip()
        if clean_url:
            fetch_image(clean_url)

    print("\n✅ All done. Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
