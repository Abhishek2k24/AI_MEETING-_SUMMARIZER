from flask import Flask
from config import Config
from routes.auth_routes import auth
from routes.meeting_routes import meeting
from routes.summary_routes import summary

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth)
app.register_blueprint(meeting)
app.register_blueprint(summary)

if __name__ == "__main__":
    app.run(debug=True)