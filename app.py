# ============================================================
# app.py — Punto de entrada NFL Countdown with Daniel
# ============================================================
# app.py — Punto de entrada NFL Countdown with Daniel
import os
from flask import Flask, redirect, url_for
from config import config_map
from app.cache.cache_manager import CacheManager

cache_manager = CacheManager()

def create_app(entorno=None):
    if entorno is None:
        entorno = os.environ.get("FLASK_ENV", "development")
    app = Flask(__name__)
    app.config.from_object(config_map.get(entorno, config_map["default"]))
    cache_manager.init_app(app)

    @app.template_filter('enumerate')
    def jinja_enumerate(iterable):
        return enumerate(iterable)

    # Configurar DB — no sobreescribir si ya fue configurada por los tests
    from app.database import database_manager as dm
    if dm._DATABASE_URI == "database/nfl_countdown.db":
        dm.configure(app.config.get("DATABASE_URI", "database/nfl_countdown.db"))

    with app.app_context():
        from app.database.database_manager import init_db
        init_db()

    _register_blueprints(app)

    @app.route("/")
    def index():
        return redirect(url_for("countdown.index"))

    @app.errorhandler(404)
    def not_found(e):
        from flask import render_template
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        from flask import render_template
        return render_template("errors/500.html"), 500

    return app

def _register_blueprints(app):
    from app.routes.auth_routes         import auth_bp
    from app.routes.countdown_routes    import countdown_bp
    from app.routes.calendar_routes     import calendar_bp
    from app.routes.stats_routes        import stats_bp
    from app.routes.live_routes         import live_bp
    from app.routes.notification_routes import notification_bp
    from app.routes.preferences_routes  import preferences_bp
    app.register_blueprint(auth_bp,          url_prefix="/auth")
    app.register_blueprint(countdown_bp,     url_prefix="/countdown")
    app.register_blueprint(calendar_bp,      url_prefix="/calendar")
    app.register_blueprint(stats_bp,         url_prefix="/stats")
    app.register_blueprint(live_bp,          url_prefix="/live")
    app.register_blueprint(notification_bp,  url_prefix="/notifications")
    app.register_blueprint(preferences_bp,   url_prefix="/preferences")

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)