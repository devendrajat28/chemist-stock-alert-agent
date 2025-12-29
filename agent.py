import json
from datetime import datetime
from marg_parser import parse_marg_stock
from whatsapp_sender import send_whatsapp_alert

with open("config.json") as f:
    config = json.load(f)

with open(config["min_stock_file"]) as f:
    MIN_STOCK = json.load(f)

STOCK_FILE = config["stock_file_path"]

def check_low_stock():
    stock_df = parse_marg_stock(STOCK_FILE)

    for _, row in stock_df.iterrows():
        item = row.iloc[0]
        current = row.iloc[1]
        minimum = MIN_STOCK.get(item)

        if minimum is None:
            continue

        if current <= minimum:
            message = (
                f"⚠️ LOW STOCK ALERT\n\n"
                f"Medicine: {item}\n"
                f"Current Stock: {int(current)}\n"
                f"Minimum Required: {minimum}\n\n"
                f"Please reorder."
            )

            print(message)
            send_whatsapp_alert(message)

if __name__ == "__main__":
    print("🟢 Chemist Agent Running...")
    check_low_stock()

import time

if __name__ == "__main__":
    print("🟢 Chemist Stock Agent Started")
    while True:
        check_low_stock()
        time.sleep(60 * 30)  
