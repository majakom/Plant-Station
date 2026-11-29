from sensors.SEN0193.SEN0193.SEN0193_config_loader import SEN0193ConfigLoader
from sensors.SEN0193.SEN0193_data.SEN0193_data import SEN0193Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
import board
from pathlib import Path

class SEN0193(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=SEN0193ConfigLoader)

    def _setup_device(self):
        """
        Setup the SEN0193 sensor
        """
        raise NotImplementedError

    def _read_humidity(self):
        raise NotImplementedError

    def publish(self):
        """
        Send record of data for SEN0193
        """
        try:
            newSEN0193Record = SEN0193Record(
                 measurement_id=self.next_id(),
                 humidity=self._read_humidity(),
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newSEN0193Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for SEN0193: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
