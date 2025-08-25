import os
import json
from enum import Enum
from typing import List
from flow import Flow


class SettingParameters(Enum):
	flow_files = 'FLOW_FILES'
	custom_module_path = 'CUSTOM_MODULE_PATH'
	

class SettingHandler:
	def __init__(self, settings_path: str):
		if not settings_path.endswith('.json'):
			raise
		
		self.settings_path = settings_path
		self.settings = json.load(open(settings_path, 'r'))
		self.parameters = SettingParameters
		
		parameter_flows = self.settings.get(self.parameters.flow_files.value, [])
		if parameter_flows:
			self.flow_files = parameter_flows
		else:
			self.flow_files = []
			self.detect_flow_files()
		
		self.flows: List[Flow] = []
		self.load_flows()
		
	def detect_flow_files(self):
		for file in os.listdir(self.settings_path):
			if file.endswith('.json'):
				self.flow_files.append(f'{self.settings_path}/{file}')
	
	def load_flows(self):
		for file in self.flow_files:
			file_flow = Flow(flow_path=file)
			self.flows.append(file_flow)
			
	def get_parameter(self, parameter: Enum):
		return self.settings.get(parameter.value, None)
