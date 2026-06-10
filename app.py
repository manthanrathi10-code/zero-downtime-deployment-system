from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Zero Downtime Deployment System - Version 1"

@app.route('/health')
def health():
    return {
        "status": "healthy",
        "version": "v1"
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)