from datetime import datetime

class PowerDataPoint:
    def __init__(self, timestamp: datetime, value: float, unit: str):
        self.timestamp = timestamp
        self.value = value
        self.unit = unit

    def to_dict(self):
        return {
            "timestamp": self.timestamp.isoformat(),
            "value": self.value,
            "unit": self.unit
        }

    @staticmethod
    def from_dict(data):
        return PowerDataPoint(
            datetime.fromisoformat(data["timestamp"]),
            data["value"],
            data["unit"]
        )