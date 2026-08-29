from flask import Flask, Blueprint
from typing import Iterable

class Flask_Application:

    def __init__(self):
        self.app = Flask(__name__)

    def run_in_dev_env(self, host:str='localhost', port:int=5000):
        self.app.run(host=host, port=5000, debug=True)

    def register_blueprints(self, blueprints:Iterable[Blueprint,]):
        for blueprint in blueprints : self.app.register_blueprint(blueprint)
        