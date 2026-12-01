from sensors.AHT20.AHT20_config_loader import AHT20ConfigLoader
from sensors.AHT20.AHT20_data.AHT20_data import AHT20Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import board
import adafruit_ahtx0
from pathlib import Path
from typing import Optional

class AHT20(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=AHT20ConfigLoader)

    def _setup_device(self):
        """
        Setup the AHT20 sensor
        """
        i2c = board.I2C()
        self.sensor = adafruit_ahtx0.AHTx0(i2c)

    def _get_humidity(self) -> Optional[float]:
        """
        Get humidity from the AHT20 sensor
        """
        try:
            return self.sensor.relative_humidity
        except Exception as e:
            self.logger.error(f"Failed reading AHT20: {e}")

    def _get_temperature(self) -> Optional[float]:
        """
        Get temperature from the AHT20 sensor
        """
        try:
            return self.sensor.temperature
        except Exception as e:
            self.logger.error(f"Failed getting temperature AHT20: {e}")

    def publish(self):
        """
        Send record of data for AHT20
        """
        try:
            newAHT20Record = AHT20Record(
                 measurement_id=self.next_id(),
                 temperature=self._get_temperature(),
                 humidity=self._get_humidity(),
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newAHT20Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for AHT20: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(20)

    def stop(self):
        self.bus.close()
