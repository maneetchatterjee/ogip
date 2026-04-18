from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any


class DataSource(ABC):
    """Base class for ingestion connectors."""

    name: str

    @abstractmethod
    def fetch(self, reference_time: datetime) -> list[dict[str, Any]]:
        """Fetch and normalize records from a source."""
