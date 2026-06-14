# Azure AI Sentiment Chatbot

GitHub URL: https://github.com/ghazalakhtar665/azure-ai-sentiment-chatbot

This project is a small traditional chatbot extended with Azure AI Language sentiment analysis. It uses the free tier of Azure AI Services through the Azure AI Text Analytics SDK for Python.

## Capabilities

- Greets the user and explains what it can do
- Responds to basic traditional chatbot commands
- Runs sentiment analysis for user-provided text using Azure AI Language
- Handles malformed, empty, or unsupported input gracefully
- Keeps API keys out of source code by reading environment variables

## Setup

1. Create an Azure AI Language resource using the free tier in the Azure Portal.
2. Copy the resource endpoint and one API key.
3. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

4. Set environment variables:

```bash
export AZURE_LANGUAGE_ENDPOINT="https://your-resource-name.cognitiveservices.azure.com/"
export AZURE_LANGUAGE_KEY="your-key-here"
```

Windows PowerShell:

```powershell
$env:AZURE_LANGUAGE_ENDPOINT="https://your-resource-name.cognitiveservices.azure.com/"
$env:AZURE_LANGUAGE_KEY="your-key-here"
```

5. Run the chatbot:

```bash
python app.py
```

## Example prompts

- `help`
- `capabilities`
- `sentiment I love learning about cloud AI services.`
- `analyze I am frustrated that my code failed, but I finally fixed it.`
- `quit`

## Security note

Do not commit Azure keys, `.env` files, screenshots containing keys, or terminal output showing secret values. This repository uses `.env.example` only.

## AI Disclosure

AI assistance was used to draft and organize the accompanying academic report and starter source code. The human author remains responsible for verifying the code, testing it with an Azure account, editing the report for accuracy, and submitting only work that matches their actual project experience.
