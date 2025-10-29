from flask import Flask
import os

app = Flask(__name__)


@app.route('/')
def home():
    return "Hello from Dockerized Flask App!"


if __name__ == '__main__':
    # Read the port from the environment so the container can be run on platforms
    # (Render, ACI, Kubernetes) that assign a port via $PORT.
    port = int(os.environ.get('PORT', '5001'))
    app.run(host='0.0.0.0', port=port)