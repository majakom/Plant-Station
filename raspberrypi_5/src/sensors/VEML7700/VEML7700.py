from sensors.VEML7700.VEML7700.VEML7700_config_loader import VEML7700ConfigLoader
from sensors.VEML7700.VEML7700_data.VEML7700_data import VEML7700Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
import board
from pathlib import Path

class VEML7700(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=VEML7700ConfigLoader)

    def _setup_device(self):
        """
        Setup the VEML7700 sensor
        """
        raise NotImplementedError

    def _read_light(self):
        raise NotImplementedError

    def publish(self):
        """
        Send record of data for VEML7700
        """
        try:
            newVEML7700Record = VEML7700Record(
                 measurement_id=self.next_id(),
                 humidity=self._read_humidity(),
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newVEML7700Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for VEML7700: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
