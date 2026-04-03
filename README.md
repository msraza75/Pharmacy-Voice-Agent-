
# 💊 Basic Pharmacy Assistant (Voice AI)

A real-time, voice-activated pharmacy assistant designed to handle drug inquiries and prescription orders over the phone. This project uses a **Large Language Model (LLM)** for reasoning, **Deepgram** for lightning-fast speech-to-text and text-to-speech, and **Twilio** for telephonic integration.

---

## 🚀 Features

* **Voice-First Interface:** Natural, real-time conversation via phone.
* **Drug Information Lookup:** Queries an Excel-based database for drug specs, pricing, and descriptions.
* **Order Management:** Allows users to place new prescription orders and check status via Order IDs.
* **Canadian Market Context:** Pre-configured for common Canadian medications and CAD pricing.
* **In-Memory Database:** Uses `Pandas` for high-performance, low-latency data retrieval during calls.

---

## 🛠️ Tech Stack

* **Brain (LLM):** OpenAI `gpt-4o-mini`
* **Speech (STT & TTS):** Deepgram (`nova-3` for listening, `aura-2-thalia-en` for speaking)
* **Telephony:** Twilio (via WebSockets)
* **Data Handling:** `Pandas` & `Openpyxl`
* **Environment:** `uv` (Fast Python package manager)

---

## 📋 Prerequisites

* **Python 3.12+**
* **Deepgram API Key:** For transcription and voice synthesis.
* **OpenAI API Key:** For the assistant's reasoning.
* **Twilio Number:** With a configured WebSocket URL (via `ngrok`).

---

## ⚙️ Setup Instructions

### 1. Clone & Install
Ensure you have `uv` installed. If not, get it at [astral.sh/uv](https://astral.sh/uv).

```bash
# Install dependencies
uv sync
```

### 2. Configure Environment
Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_key
DEEPGRAM_API_KEY=your_deepgram_key
```

### 3. Prepare the Inventory
Ensure your `pharmacy_inventory.xlsx` is in the root directory. It should contain the following columns:
`medicine_id`, `name`, `price_cad`, `description`, `availability`.

---

## 🏃 Running the Assistant

1.  **Start the Server:**
    ```bash
    uv run main.py
    ```
2.  **Expose to the Internet:**
    Use `ngrok` to create a tunnel to your local port (usually 5000):
    ```bash
    ngrok http 5000
    ```
3.  **Update Twilio:**
    Copy the `wss://` URL from ngrok and paste it into your Twilio Console under the Voice configuration for your phone number.

---

## 🧩 How It Works

1.  **Phone Call:** A user calls the Twilio number.
2.  **Stream:** Twilio streams the raw audio via **WebSockets** to the local server.
3.  **STT:** **Deepgram** converts the audio to text in real-time.
4.  **Think:** **GPT-4o-mini** processes the text, decides if it needs to call a function (like `get_drug_info`), and generates a response.
5.  **DB Lookup:** If a function is called, the system queries the **Pandas** in-memory database.
6.  **TTS:** The text response is converted back to audio by **Deepgram**.
7.  **Reply:** The audio is sent back through the WebSocket to the user's phone.

---

## 📂 Project Structure

* `main.py`: The WebSocket server handling audio streams and provider coordination.
* `Medicine_functions.py`: The logic for drug lookups and ordering.
* `Medicine_DB.py`: Logic for loading and searching the Excel inventory.
* `config.json`: Defines the agent's persona, provider settings, and tool definitions.
* `pharmacy_inventory.xlsx`: The source of truth for all medical data. Sample data.

---

## 🤝 Contributing
Contributions are welcome! If you're looking to develop a basic-level voice agent, feel free to fork this repo and add new features like SMS confirmation or insurance verification.

---

### 🛡️ Disclaimer
*This is a demo application and is not intended for real-world medical advice or clinical use. Always consult a healthcare professional.*