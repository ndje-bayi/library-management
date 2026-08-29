from dataclasses import dataclass
import json
from typing import Any, Dict

@dataclass
class Simple_Base_Dataclass:

    id : str
    
    def jsonify(self) -> Dict[str, Any]:
        return self.__dict__
    
    def stringify(self, **kwargs) -> str:
        return json.dumps(self.__dict__, **kwargs)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        return cls(**{k:v for k, v in data.items() if k in cls.__dict__['__annotations__']})
    
    @classmethod
    def from_json_string(cls, json_str: str):
        return cls.from_dict(json.loads(json_str))

    def __hash__(self):
        return hash(self.id)
