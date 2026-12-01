from sensors.sensor_base.sensor_data_base.sensor_data_base import *

import board
import json
from pydantic import BaseModel, field_validator

class AHT20HardwareData(BaseModel):
    address: object = 0x38
    I2C_bus: int = 0

class AHT20Record(SensorTelemetryBase):
    temperature: float = 0.0
    humidity: float = 0.0

    def get_full_message(self) -> str:
        message = {
            "sourceMessageId": self.measurement_id,
            "temperatureCelsius": self.temperature,
            "relativeHumidityPercent": self.humidity,
            "measuredAtUtc": self.timestamp.isoformat(),
        }
        return json.dumps(message)



