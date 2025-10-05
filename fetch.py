import requests
import json

def fetch_and_save_preview():
    api_base_url = "https://pr0gramm.com/api/items/get"
    img_base_url = "https://img.pr0gramm.com/"
    params = {
        "flags": 1,
        "limit": 10
    }
    response = requests.get(api_base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        if "items" in data:
            for item in data["items"]:
                preview_path = item.get("preview")
                if preview_path is None:
                    preview_path = item.get("thumb")
                if preview_path and not preview_path.endswith("-preview.mp4"):
                    preview_url = img_base_url + preview_path
                    preview_response = requests.get(preview_url)
                    if preview_response.status_code == 200:
                        with open("pr0gramm_preview.jpg", "wb") as f:
                            f.write(preview_response.content)
                        print(f"Saved preview image from item ID {item['id']} to pr0gramm_preview.jpg")
                        return
    print("Failed to fetch or save image")

fetch_and_save_preview()
