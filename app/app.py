from flask import Flask, jsonify
import yaml

app = Flask(__name__)

with open("config.yaml") as f:
    config = yaml.safe_load(f)

@app.route("/")
def home():
    return f"Welcome to {config['app_name']}"

@app.route("/api/status")
def status():
    return jsonify({"status": "running", "version": config['version']})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config['port'])

