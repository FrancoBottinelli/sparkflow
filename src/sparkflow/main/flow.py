import json
import datetime
from pydantic import BaseModel
from typing import List, Dict, Any


class FlowStep(BaseModel):
	id: str
	module: str
	resolve: str | None
	reject: str | None
	pos_x: int
	pos_y: int
	configuration: Dict


class FlowConfiguration(BaseModel):
	author: str
	date_created: datetime.datetime
	vars: Dict[str, Any]
	steps: List[FlowStep]


class Flow:
	def __init__(self, flow_path: str):
		flow_data = json.load(open(flow_path, 'r'))
		self.config = FlowConfiguration(**flow_data)
		json_steps = [step.model_dump_json() for step in self.config.steps]
		steps = [FlowStep(**step) for step in self.evaluate_variable_injection(json_object=json_steps)]
		self.config.steps = steps
	
	@property
	def flattened_variables(self):
		flattened_variables = {}
		for k, v in self.config.vars.items():
			str_key = k
			while isinstance(v, dict):
				for k2, v2 in v.items():
					str_key += f'.{k2}'
					v = v2
			flattened_variables[str_key] = v
		return flattened_variables
	
	def evaluate_variable_injection(self, json_object: List | Dict) -> List | Dict:
		json_str = json.dumps(json_object)
		for key, value in self.flattened_variables.items():
			json_str = json_str.replace('{' + key + '}', str(value))
		json_object = json.loads(json_str)
		if isinstance(json_object, list):
			return [json.loads(json_str) for json_str in json_object]
		else:
			return json_object

	def execute(self):
		...
