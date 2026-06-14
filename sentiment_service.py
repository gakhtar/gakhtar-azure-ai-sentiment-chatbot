"""Azure AI Language sentiment analysis wrapper."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError

from .config import AzureLanguageConfig


@dataclass
class SentimentResult:
    sentiment: str
    positive: float
    neutral: float
    negative: float
    raw_text: str

    def summary(self) -> str:
        return (
            f"Sentiment: {self.sentiment}\n"
            f"Confidence scores - positive: {self.positive:.2f}, "
            f"neutral: {self.neutral:.2f}, negative: {self.negative:.2f}"
        )


class SentimentService:
    """Encapsulates Azure Text Analytics client calls."""

    def __init__(self, config: AzureLanguageConfig):
        self.config = config
        self._client: Optional[TextAnalyticsClient] = None
        if config.is_configured:
            self._client = TextAnalyticsClient(
                endpoint=config.endpoint,
                credential=AzureKeyCredential(config.key),
            )

    @property
    def is_ready(self) -> bool:
        return self._client is not None

    def analyze(self, text: str) -> SentimentResult:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("Please provide text to analyze.")
        if not self._client:
            raise RuntimeError(
                "Azure AI Language is not configured. Set AZURE_LANGUAGE_ENDPOINT and AZURE_LANGUAGE_KEY."
            )

        try:
            response = self._client.analyze_sentiment([cleaned])[0]
        except AzureError as exc:
            raise RuntimeError(f"Azure AI request failed: {exc}") from exc

        scores = response.confidence_scores
        return SentimentResult(
            sentiment=response.sentiment,
            positive=float(scores.positive),
            neutral=float(scores.neutral),
            negative=float(scores.negative),
            raw_text=cleaned,
        )
