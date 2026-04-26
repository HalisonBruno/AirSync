# AirSync_AI 🔄

An intelligent automation pipeline that integrates **Airtable**, **Google Gemini AI**, and **Telegram** using pure **REST API** calls. 

This project demonstrates how to bridge database records with AI processing and instant messaging notifications through a clean, interactive **Streamlit** interface.

![Project Screenshot](print.jpg)

## 🚀 Overview

AirSync_AI follows a three-step automation flow:
1. **Fetch:** Retrieves the latest record from a specific Airtable base via REST API.
2. **Process:** Sends the data to Google's Gemini 1.5 Flash model to generate a professional summary or description.
3. **Notify:** Dispatches the AI-generated text to a designated Telegram chat or group.

## 🛠️ Tech Stack

- **Python** and **Requests** (for REST API calls).
- **Streamlit** (web interface).
- **Google Gemini API** (Generative AI).
- **Airtable API** and **Telegram Bot API**.

## 📦 Installation & Usage

1. Install dependencies: `pip install streamlit requests`
2. Run the application: `streamlit run app.py`

---
Developed by [Halison Bruno](https://github.com/halisonbruno)