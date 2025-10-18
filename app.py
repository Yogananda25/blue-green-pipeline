from flask import Flask
import os

app = Flask(__name__)

version = os.environ.get('APP_VERSION', 'Blue')

@app.route('/')
def hello():
    return f'<h1>Hello! This is the {version} version of the application.</h1>'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)