# 🎨 QR Code Generator Pro API

[![Run on RapidAPI](https://img.shields.io/badge/Run%20on-RapidAPI-blue?style=for-the-badge&logo=rapid)](https://rapidapi.com/junioroliveira944/api/qr-code-generator-pro6)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow?style=for-the-badge&logo=python)](https://www.python.org/)

**The official SDK and example collection for the QR Code Generator Pro API. Learn how to programmatically generate high-resolution, designer-quality QR codes with embedded logos, custom color palettes, and modern dot styles (rounded, gapped, circle).**
**The ultimate API for generating branded, high-resolution QR Codes with custom logos, styles, and colors.**

Stop using boring black-and-white QR codes. Elevate your brand with codes that fit your visual identity.

👉 **[Get your API Key Here](https://rapidapi.com/junioroliveira944/api/qr-code-generator-pro6)**

---

## ✨ Features

* **Custom Logos:** Automatically center and embed your brand logo.
* **Modern Styles:** Choose between `rounded`, `circle`, `gapped`, and `square` dots.
* **Color Control:** Define specific Hex colors for dots and background.
* **High Resolution:** Perfect for print (menus, billboards) and digital.
* **Privacy Focused:** Zero-retention policy. Images are deleted after generation.

---

## 🚀 Quick Start

### 1. Python Example

```python
import requests

url = "[https://qr-code-generator-pro6.p.rapidapi.com/generate](https://qr-code-generator-pro6.p.rapidapi.com/generate)"

# Configure your QR Code
payload = {
    "data": "[https://www.yoursite.com](https://www.yoursite.com)",
    "style": "rounded",          # Try: 'circle', 'gapped', 'square'
    "fill_color": "#4F46E5",     # Indigo Blue
    "back_color": "white",
    "box_size": "12"
}

# Upload your Logo (Optional)
files = {
    "logo": open("my_logo.png", "rb") 
}

headers = {
    "X-RapidAPI-Key": "YOUR_RAPIDAPI_KEY",
    "X-RapidAPI-Host": "qr-code-generator-pro6.p.rapidapi.com"
}

response = requests.post(url, data=payload, files=files, headers=headers)

if response.status_code == 200:
    with open("branded_qr.png", "wb") as f:
        f.write(response.content)
    print("✅ QR Code generated successfully!")
else:
    print("Error:", response.text)
```   
### 2. JavaScript (Node.js) Example

```JavaScript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

const form = new FormData();
form.append('data', '[https://www.yoursite.com](https://www.yoursite.com)');
form.append('style', 'circle');
form.append('fill_color', '#FF0000');
form.append('logo', fs.createReadStream('logo.png'));

const options = {
  method: 'POST',
  url: '[https://qr-code-generator-pro6.p.rapidapi.com/generate](https://qr-code-generator-pro6.p.rapidapi.com/generate)',
  headers: {
    'X-RapidAPI-Key': 'YOUR_RAPIDAPI_KEY',
    'X-RapidAPI-Host': 'qr-code-generator-pro6.p.rapidapi.com',
    ...form.getHeaders()
  },
  data: form,
  responseType: 'arraybuffer'
};

try {
    const response = await axios.request(options);
    fs.writeFileSync('result.png', response.data);
    console.log("✅ QR Code saved!");
} catch (error) {
    console.error(error);
}
```

## 💎 Pricing

We offer a generous **Free Tier** for testing and development.

| Plan | Requests | Feature |
| :--- | :--- | :--- |
| **Basic** | 50 / mo | Free testing |
| **Pro** | 5,000 / mo | Commercial use |
| **Ultra** | 20,000 / mo | High volume |
| **Mega** | 100,000 / mo | Enterprise High volume |

[Subscribe on RapidAPI](https://rapidapi.com/junioroliveira944/api/qr-code-generator-pro6/pricing)

---

## 📄 License

This SDK is open-source (MIT). The API service is provided via RapidAPI.