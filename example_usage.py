import requests
import os

# --- SETUP ---
# Get your key at: https://rapidapi.com/junioroliveira944/api/qr-code-generator-pro6
API_KEY = "YOUR_API_KEY_HERE"
HOST = "qr-code-generator-pro6.p.rapidapi.com"


def generate_branded_qr():
    url = f"https://{HOST}/generate"

    # Create a dummy logo for testing if not exists
    if not os.path.exists("test_logo.png"):
        from PIL import Image
        img = Image.new('RGB', (50, 50), color='red')
        img.save('test_logo.png')

    payload = {
        "data": "https://github.com/junioroliveira944",  # Link to your profile?
        "style": "circle",
        "fill_color": "#000000",
        "back_color": "#FFFFFF",
        "box_size": "10"
    }

    files = {
        "logo": open("test_logo.png", "rb")
    }

    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": HOST
    }

    print("🚀 Sending request...")
    response = requests.post(url, data=payload, files=files, headers=headers)

    if response.status_code == 200:
        with open("result_qr.png", "wb") as f:
            f.write(response.content)
        print("✅ Saved to result_qr.png")
    else:
        print("❌ Error:", response.text)


if __name__ == "__main__":
    if API_KEY == "YOUR_API_KEY_HERE":
        print("⚠️ Please edit the file and paste your RapidAPI Key first!")
    else:
        generate_branded_qr()
