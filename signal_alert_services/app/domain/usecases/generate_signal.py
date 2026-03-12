from app.domain.entities.signal import Signal, SignalCategory, SignalType, Sentiment
import random
from textblob import TextBlob

def generate_signal(event: dict) -> Signal:
    title_lower = event['title'].lower()
    if "launch" in title_lower or "deployment" in title_lower:
        category = SignalCategory.STRATEGIC_ACTIVITY
        signal_type = SignalType.OPERATIONAL
        reason = "Indicates active operational deployment"
    elif "election" in title_lower or "vote" in title_lower:
        category = SignalCategory.OPERATIONAL_ACTIVITY
        signal_type = SignalType.ALERT
        reason = "Political event monitoring"
    else:
        category = SignalCategory.THREAT
        signal_type = SignalType.WARNING
        reason = "Potentially risky or negative activity"

    confidence = round(random.uniform(0.6, 0.95), 2)

    sentiment_score = TextBlob(event['description']).sentiment.polarity
    if sentiment_score > 0.1:
        sentiment = Sentiment.POSITIVE
    elif sentiment_score < -0.1:
        sentiment = Sentiment.NEGATIVE
    else:
        sentiment = Sentiment.NEUTRAL

    return Signal(
        id=event["id"],
        event_id=event["id"],
        title=event["title"],
        category=category,
        signal_type=signal_type,
        confidence=confidence,
        reason=reason,
        sentiment=sentiment
    )

def intelligence_summary(signal: Signal) -> str:
    return (f"{signal.title} represents a {signal.signal_type.value}. "
            f"This falls under {signal.category.value} category with confidence score of {signal.confidence}. "
            f"Sentiment: {signal.sentiment.value}. Reason: {signal.reason}.")