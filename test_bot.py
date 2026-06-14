from azure_sentiment_chatbot.bot import TraditionalSentimentBot


class FakeSentimentService:
    def analyze(self, text):
        class Result:
            def summary(self):
                return "Sentiment: positive\nConfidence scores - positive: 0.99, neutral: 0.01, negative: 0.00"
        return Result()


def test_help_response_lists_capabilities():
    bot = TraditionalSentimentBot(FakeSentimentService())
    assert "Capabilities" in bot.respond("help")


def test_empty_input_is_handled():
    bot = TraditionalSentimentBot(FakeSentimentService())
    assert "did not receive" in bot.respond("   ")


def test_sentiment_command_calls_service():
    bot = TraditionalSentimentBot(FakeSentimentService())
    assert "Sentiment: positive" in bot.respond("sentiment I love this assignment")


def test_unknown_input_has_fallback():
    bot = TraditionalSentimentBot(FakeSentimentService())
    assert "not sure" in bot.respond("random unsupported input")
