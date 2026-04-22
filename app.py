from flask import Flask, render_template, request, flash
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv
import os
import urllib.error

# .env を読み込む
load_dotenv()

app = Flask(__name__)
app.secret_key = "your-secret-key"

# 環境変数から Token と Channel を取得
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        message = request.form.get("message")

        if not message:
            flash("メッセージを入力してください。", "error")
            return render_template("index.html")

        client = WebClient(token=SLACK_BOT_TOKEN)

        try:
            client.chat_postMessage(channel=CHANNEL_ID, text=message)
            flash("メッセージを送信しました！", "success")

        except SlackApiError as e:
            flash(f"Slack API エラー: {e.response['error']}", "error")

        except urllib.error.URLError as e:
            flash(f"ネットワークエラー（SSL など）: {e.reason}", "error")

        except Exception as e:
            flash(f"その他のエラー: {str(e)}", "error")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
