from flask import Flask, render_template, jsonify
import subprocess
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run-hello', methods=['POST'])
def run_hello():
    try:
        # Execute the hello.py script and capture output
        result = subprocess.check_output(["python", "hello.py"], stderr=subprocess.STDOUT)
        output = result.decode("utf-8").strip()
        return jsonify({"success": True, "output": output})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == "__main__":
    # Get port from environment variable for Railway
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
