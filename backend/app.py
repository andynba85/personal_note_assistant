import os
import logging
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from routes import chat_bp

# 設定日誌記錄 (Logging)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('assistant.log', encoding='utf-8')
    ]
)

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# 註冊 Blueprint
app.register_blueprint(chat_bp)


@app.get("/")
def health():
    return {"status": "ok", "message": "個人化 AI 助理後端運行中"}


if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug)
