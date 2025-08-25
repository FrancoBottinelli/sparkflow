import os

SETTINGS_PATH = os.getenv('INFLOW_SETTINGS_FILE_PATH', 'inflow_settings.json')
MODULES_PATH = os.getenv('MODULES_PATH', 'sparkflow.modules')
