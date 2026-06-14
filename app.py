"""Command-line entry point for the Azure AI Sentiment Chatbot."""

from azure_sentiment_chatbot.bot import TraditionalSentimentBot
from azure_sentiment_chatbot.config import load_config
from azure_sentiment_chatbot.sentiment_service import SentimentService


def main() -> None:
    config = load_config()
    service = SentimentService(config)
    bot = TraditionalSentimentBot(service)

    print("Azure AI Sentiment Chatbot")
    print("Type 'help' for commands or 'quit' to exit.")
    if not service.is_ready:
        print("Warning: Azure environment variables are not configured; sentiment analysis will not run.")

    while True:
        user_text = input("You: ")
        response = bot.respond(user_text)
        print(f"Bot: {response}")
        if user_text.strip().lower() in {"quit", "exit", "bye"}:
            break


if __name__ == "__main__":
    main()
