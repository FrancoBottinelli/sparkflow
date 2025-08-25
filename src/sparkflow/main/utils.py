import re
import ast
from typing import List, Dict
from importlib import resources
from sparkflow.modules.module import SparkflowModule


def list_modules(component_dirs: List[str]) -> Dict[str, Dict[str, str]]:
	module_listings = {}
	pattern = re.compile(r'^[A-Za-z_-]+$')
	for component_dir in component_dirs:
		path = resources.files(component_dir)
		for component_path in path.iterdir():
			component = component_path.name
			if pattern.match(component) and not component.startswith('_'):
				for file_path in component_path.iterdir():
					file = file_path.name
					if file.endswith('.py'):
						for module_name in get_inflow_modules(py_file_path=str(file_path)):
							unextended_file = file.split('.')[0]
							import_path = f'{component_dir}.{component}.{unextended_file}.{module_name}'
							module_listings.setdefault(component, {})[module_name] = import_path
	return module_listings


def get_inflow_modules(py_file_path: str) -> List[str]:
	with open(py_file_path, "r", encoding="utf-8") as f:
		tree = ast.parse(f.read(), filename=str(py_file_path))
	
	inflow_modules = []
	for node in ast.walk(tree):
		if isinstance(node, ast.ClassDef):
			for base in node.bases:
				if isinstance(base, ast.Name) and base.id == SparkflowModule.__name__:
					inflow_modules.append(node.name)
	return inflow_modules


def get_modules_by_component(module_listings: Dict):
	return {component: list(modules.keys()) for component, modules in module_listings.items()}
