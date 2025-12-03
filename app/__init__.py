import os
from flask import Flask

def create_app(config_object=None):
    app = Flask(__name__, static_folder='static', template_folder='templates')
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config.setdefault('UPLOAD_FOLDER', os.path.join(basedir, 'static', 'uploads'))
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # register routes blueprint
    from .routes import main
    app.register_blueprint(main)

    return app