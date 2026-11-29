from sensors.VEML7700.VEML7700_data.VEML7700_data import VEML7700HardwareData
from sensors.sensor_base.sensor_config_loader_base import SensorConfigLoaderBase
from sensors.sensor_base.sensor_data_base.topic_data_base import *

from pathlib import Path
import yaml

class VEML7700ConfigLoader(SensorConfigLoaderBase):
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
            self.pin = VEML7700HardwareData(pin=self.config_hardware["pin"]).pin
        except Exception as e:
            self.logger.error(f"Failed loading config file for SEN0193: {self.config_pathname} - {e}")
