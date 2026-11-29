from sensors.DS18B20.DS18B20_data.DS18B20_data import DS18B20HardwareData
from sensors.sensor_base.sensor_config_loader_base import SensorConfigLoaderBase
from sensors.sensor_base.sensor_data_base.topic_data_base import *

from pathlib import Path
import yaml

class DS18B20ConfigLoader(SensorConfigLoaderBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname)
        self._setup()

    def _setup(self):
        self._setup_logging()
        self._config_setter()

    def _config_setter(self):
        """
        Load config for path "res/sensors/*.yaml"
        """
        try:
            self.pin = DS18B20HardwareData(pin=self.config_hardware["pin"]).pin
        except Exception as e:
            self.logger.error(f"Failed loading config file for DS18B20: {self.config_pathname} - {e}")
