import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = 'https://activedesign.kg/'
response = requests.get(url, verify=False)
soup = BeautifulSoup(response.text, 'html.parser')

# Create directory for images
os.makedirs('activedesign_images', exist_ok=True)

success_count = 0

for i, img in enumerate(soup.find_all('img')):
    img_url = urljoin(url, img.get('src'))
    
    print(f"\nProcessing image {i+1}: {img_url}")
    
    try:
        # Get the image content
        img_response = requests.get(img_url, stream=True, verify=False)
        img_response.raise_for_status()
        
        # Determine file extension
        content_type = img_response.headers.get('content-type', '')
        if 'image/jpeg' in content_type:
            ext = '.jpg'
        elif 'image/png' in content_type:
            ext = '.png'
        elif 'image/svg+xml' in content_type:
            ext = '.svg'
        else:
            ext = os.path.splitext(img_url)[1] or '.bin'
        
        # Save the image
        filename = f"activedesign_images/image_{i}{ext}"
        with open(filename, 'wb') as f:
            for chunk in img_response.iter_content(1024):
                f.write(chunk)
                
        print(f"Successfully saved: {filename}")
        success_count += 1
        
    except Exception as e:
        print(f"Failed to download {img_url}: {str(e)}")

print(f"\nDownload completed with {success_count} successful downloads.")