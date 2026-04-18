from datetime import UTC, datetime

from data_pipeline.sources.base import DataSource


class EventSource(DataSource):
    """Mock events connector with normalized headline events."""

    name = "mock_events"

    def fetch(self, reference_time: datetime) -> list[dict[str, object]]:
        now = reference_time.astimezone(UTC)
        return [
            {
                "title": "Major chipmaker expands AI capacity",
                "category": "technology",
                "region": "Global",
                "event_time": now,
                "source": self.name,
                "url": "https://example.com/news/chipmaker-ai-capacity",
                "sentiment_score": 0.4,
            }
        ]
