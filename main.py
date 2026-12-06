import requests, time

TELEGRAM_TOKEN = "9017799647:AAF26sjs-JL_GWWgQ0NmWYUrOnBjX1PWI8E"
CHAT_ID = "1412691928"

def send_msg(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text, "parse_mode": "Markdown"}
    try:
        requests.post(url, data=data, timeout=10)
        print("Signal bhej diya!")
    except Exception as e:
        print("Error:", e)

def get_gold_data():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/GC=F?range=5d&interval=15m"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers, timeout=15).json()
    result = r['chart']['result'][0]
    closes = [x for x in result['indicators']['quote'][0]['
