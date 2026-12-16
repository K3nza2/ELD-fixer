from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_sdk import WebClient

import os
from dotenv import load_dotenv

load_dotenv()
APP_LEVEL_TOKEN = os.getenv("APP_LEVEL_TOKEN")
BOT_LEVEL_TOKEN = os.getenv("BOT_LEVEL_TOKEN")

app = App(token=BOT_LEVEL_TOKEN)

@app.message("BLE")
def message_hello(message,say):
    print("Primljena poruka:", message)
    text = message.get("text", "")
    say(f"{text[-12:]}")

if __name__ == "__main__":
    SocketModeHandler(app,APP_LEVEL_TOKEN).start()