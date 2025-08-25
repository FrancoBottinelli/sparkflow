from sparkflow.main.constants import SETTINGS_PATH
from sparkflow.main.setting_handler import SettingHandler

settings = SettingHandler(settings_path=SETTINGS_PATH)

for flow in settings.flows:
	flow.execute()
