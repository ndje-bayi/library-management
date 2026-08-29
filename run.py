from app.infrastructure.gui.web.flask.app import Flask_Application
from app.infrastructure.gui.web.flask.blueprints import category_blueprint

app = Flask_Application()
app.register_blueprints(
    (
        category_blueprint,
    )
)
app.run_in_dev_env()
