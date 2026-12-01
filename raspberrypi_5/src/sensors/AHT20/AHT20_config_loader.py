from sensors.AHT20.AHT20_data.AHT20_data import AHT20HardwareData
from sensors.sensor_base.sensor_config_loader_base import SensorConfigLoaderBase
from sensors.sensor_base.sensor_data_base.topic_data_base import *

from pathlib import Path
import yaml

class AHT20ConfigLoader(SensorConfigLoaderBase):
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
            config = AHT20HardwareData(
                address=self.config_hardware["address"],
                I2C_bus=self.config_hardware["I2C_bus"]
            )
            self.address = config.address
            self.I2C_bus = config.I2C_bus
        except Exception as e:
            self.logger.error(f"Failed loading config file for AHT20: {self.config_pathname} - {e}")
