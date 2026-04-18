from datetime import UTC, datetime
import math

from data_pipeline.sources.base import DataSource


class CryptoSource(DataSource):
    """Mock crypto connector using deterministic synthetic prices."""

    name = "mock_crypto"

    def fetch(self, reference_time: datetime) -> list[dict[str, object]]:
        now = reference_time.astimezone(UTC)
        base = now.hour * 60 + now.minute
        return [
            {
                "asset_symbol": "BTCUSD",
                "metric": "price",
                "value": 65000 + math.sin(base / 8) * 180,
                "timestamp": now,
                "source": self.name,
            },
            {
                "asset_symbol": "ETHUSD",
                "metric": "price",
                "value": 3200 + math.cos(base / 9) * 45,
                "timestamp": now,
                "source": self.name,
            },
        ]
