from datetime import UTC, datetime

from data_pipeline.sources.base import DataSource


class MacroSource(DataSource):
    """Mock macro connector for GDP and inflation."""

    name = "mock_macro"

    def fetch(self, reference_time: datetime) -> list[dict[str, object]]:
        now = reference_time.astimezone(UTC)
        return [
            {
                "indicator": "gdp_growth",
                "country": "US",
                "frequency": "quarterly",
                "value": 2.2,
                "timestamp": now,
                "source": self.name,
            },
            {
                "indicator": "inflation",
                "country": "US",
                "frequency": "monthly",
                "value": 3.0,
                "timestamp": now,
                "source": self.name,
            },
        ]
