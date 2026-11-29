from sensors.DS18B20.DS18B20.DS18B20_config_loader import DS18B20ConfigLoader
from sensors.DS18B20.DS18B20_data.DS18B20_data import DS18B20Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
import board
from pathlib import Path

class DS18B20(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=DS18B20ConfigLoader)

    def _setup_device(self):
        """
        Setup the DS18B20 sensor
        """
        raise NotImplementedError

    def _get_temperature(self) -> float:
        raise NotImplementedError

    def publish(self):
        """
        Send record of data for DS18B20
        """
        try:
            newDS18B20Record = DS18B20Record(
                 measurement_id=self.next_id(),
                 temperature=self._get_temperature(),
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newDS18B20Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for DS18B20: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
