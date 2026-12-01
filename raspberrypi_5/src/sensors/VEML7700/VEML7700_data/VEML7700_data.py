from sensors.sensor_base.sensor_data_base.sensor_data_base import *

import board
import json
from pydantic import BaseModel, field_validator

class VEML7700HardwareData(BaseModel):
    pin: object = board.D4

    @field_validator("pin", mode="before")
    @classmethod
    def resolve_pin(cls, value):
        if isinstance(value, str) and value.startswith("board."):
            pin_name = value.split(".", 1)[1]
            return getattr(board, pin_name)
        return value

class VEML7700Record(SensorTelemetryBase):
    illuminance: float = 0.0

    def get_full_message(self) -> str:
        message = {
            "sourceMessageId": self.measurement_id,
            "illuminance": self.illuminance,
            "measuredAtUtc": self.timestamp.isoformat(),
        }
        return json.dumps(message)



