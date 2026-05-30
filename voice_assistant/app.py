import pkgutil
import importlib
from flask import Flask, render_template, request, jsonify


def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    # dynamically register blueprints found in the `apps` package
    try:
        import apps
        for _, name, _ in pkgutil.iter_modules(apps.__path__):
            mod = importlib.import_module(f"apps.{name}")
            if hasattr(mod, "bp"):
                app.register_blueprint(mod.bp, url_prefix=f"/{name}")
    except Exception:
        # no apps package or registration failed — continue silently
        pass

    from .commands import process_command

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/command', methods=['POST'])
    def command():
        data = request.json or {}
        text = data.get('text', '')
        response = process_command(text)
        return jsonify({"response": response})

    return app
