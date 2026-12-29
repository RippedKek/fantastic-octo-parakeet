import os

from flask import Flask

from shop import db, orders


def create_app():
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ["SHOP_SECRET_KEY"],
        DATABASE=os.environ.get("SHOP_DATABASE", "shop.db"),
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.teardown_appcontext(db.close)
    app.register_blueprint(orders.bp)
    return app
