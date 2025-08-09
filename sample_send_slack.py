import requests
import json


# Webhook URL (Slackで発行したもの)
WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def send_slack_message(text):
    payload = {"text": text}
    response = requests.post(WEBHOOK_URL, data=json.dumps(payload))

    if response.status_code != 200:
        raise Exception(f"Slack送信失敗： {response.status_code}, {response.text}")


if __name__ == "__main__":
    send_slack_message("毎朝の定期実行です。 🤩")