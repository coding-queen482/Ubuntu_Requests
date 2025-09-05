import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error if bad status code
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            # Generate unique filename if none found
            filename = f"image_{hashlib.md5(url.encode()).hexdigest()[:8]}.jpg"
        
        filepath = os.path.join("Fetched_Images", filename)
        
        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Skipped duplicate: {filename}")
            return
        
        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get multiple URLs separated by commas
    urls = input("Please enter image URL(s) (comma-separated): ").split(",")
    
    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
