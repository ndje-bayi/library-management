from app.infrastructure.gui.web.flask.app import Flask_Application
from app.infrastructure.gui.web.flask.blueprints import *


app = Flask_Application()
app.register_blueprints(
    (
        category_blueprint,
        resources_blueprint
    )
)
app.run_in_dev_env()
