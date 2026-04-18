from datetime import UTC, datetime
import math

from data_pipeline.sources.base import DataSource


class StockSource(DataSource):
    """Mock stock connector using deterministic synthetic prices."""

    name = "mock_stock"

    def fetch(self, reference_time: datetime) -> list[dict[str, object]]:
        now = reference_time.astimezone(UTC)
        base = now.hour * 60 + now.minute
        return [
            {
                "asset_symbol": "AAPL",
                "metric": "price",
                "value": 185 + math.sin(base / 15) * 3,
                "timestamp": now,
                "source": self.name,
            },
            {
                "asset_symbol": "MSFT",
                "metric": "price",
                "value": 410 + math.cos(base / 12) * 4,
                "timestamp": now,
                "source": self.name,
            },
        ]
