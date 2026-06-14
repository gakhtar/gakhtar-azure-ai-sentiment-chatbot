"""Traditional rule-based chatbot with Azure AI sentiment analysis integration."""

from __future__ import annotations

from .sentiment_service import SentimentService


class TraditionalSentimentBot:
    """A simple chatbot that combines rules with Azure AI sentiment analysis."""

    def __init__(self, sentiment_service: SentimentService):
        self.sentiment_service = sentiment_service

    def respond(self, user_input: str) -> str:
        text = (user_input or "").strip()
        lower = text.lower()

        if not text:
            return "I did not receive any text. Type 'help' to see what I can do."

        if lower in {"quit", "exit", "bye"}:
            return "Goodbye. Thanks for testing the Azure AI Sentiment Chatbot."

        if lower in {"hello", "hi", "hey"}:
            return "Hello. I can analyze the sentiment of a sentence using Azure AI Language."

        if lower in {"help", "capabilities", "what can you do?"}:
            return (
                "Capabilities:\n"
                "1. Respond to greetings and basic commands.\n"
                "2. Analyze sentiment using Azure AI Language.\n"
                "3. Handle empty or malformed input.\n\n"
                "Try: sentiment I am excited about this project."
            )

        if lower.startswith("sentiment ") or lower.startswith("analyze "):
            prompt_text = text.split(" ", 1)[1] if " " in text else ""
            try:
                return self.sentiment_service.analyze(prompt_text).summary()
            except (ValueError, RuntimeError) as exc:
                return f"Unable to analyze sentiment: {exc}"

        return (
            "I am not sure how to answer that. Type 'help' for commands, or start with "
            "'sentiment' followed by the text you want analyzed."
        )
