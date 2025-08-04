from flask import Flask
from routes.users import users_blueprint
from database import init_db, close_db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Register blueprints
app.register_blueprint(users_blueprint)

# Database lifecycle management
@app.before_first_request
def initialize_db():
    init_db()

@app.teardown_appcontext
def shutdown_db(exception=None):
    close_db()

if __name__ == '__main__':
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)