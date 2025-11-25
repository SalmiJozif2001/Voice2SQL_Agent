# 🎙️ Voice2SQL Agent

**Voice2SQL Agent** is an intelligent application that converts voice commands into SQL queries using AI, executes them against your database, and displays the results instantly.

It uses **OpenAI Whisper** for offline speech-to-text, **OpenRouter (LLMs)** for SQL generation, and **Streamlit** for an interactive user interface.

---

## 🚀 Features

- **🗣️ Voice-to-Text:** Uses local Whisper models (CPU optimized) for accurate transcription.
- **🧠 AI-Powered:** Supports various LLMs (GPT-4o, Llama 3, Mistral) via OpenRouter.
- **🔌 Multi-DB Support:** Connects to PostgreSQL, MySQL, and SQLite.
- **🛡️ Secure:** Generates SQL based on your actual database schema without uploading data.
- **🐳 Dockerized:** Ready to deploy with Docker & Docker Compose.
- **🧪 Tested:** Includes unit tests for core components.

---

## 📂 Project Structure

```text
Voice2SQL_Agent/
│
├── app/                      # Source Code
│   ├── ai_agent/             # AI Logic (OpenRouter integration)
│   ├── config/               # Configuration Models
│   ├── database/             # Database Connector & Schema Extraction
│   ├── transcriber/          # Whisper Service
│   └── main.py               # Streamlit Frontend
│
├── models/                   # Local cache for Whisper models
├── tests/                    # Unit tests
├── Dockerfile                # Docker build instructions
├── docker-compose.yml        # Docker orchestration
├── requirements.txt          # Python dependencies
├── setup.py                  # Package installer
└── .env                      # API Keys (Not committed)