from sensors.AHT20.AHT20.AHT20_config_loader import AHT20ConfigLoader
from sensors.AHT20.AHT20_data.AHT20_data import AHT20Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
import board
from pathlib import Path

class AHT20(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=AHT20ConfigLoader)

    def _setup_device(self):
        """
        Setup the AHT20 sensor
        """
        raise NotImplementedError

    def _read_temperature(self) -> float:
        raise NotImplementedError

    def _read_humidity(self) -> float:
        raise NotImplementedError

    def publish(self):
        """
        Send record of data for AHT20
        """
        try:
            newAHT20Record = AHT20Record(
                 measurement_id=self.next_id(),
                 temperature=self._read_temperature(),
                 humidity=self._read_humidity(),
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newAHT20Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for AHT20: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
