import time
import requests
from plyer import notification

coin_id = "bitcoin"
currency = "usd"
check_interval = 60
last_price = 0

def get_crypto_price():
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={currency}"
    try:
        response = requests.get(url)
        data = response.json()
        return data[coin_id][currency]
    except Exception:
        return None

while True:
    current_price = get_crypto_price()
    
    if current_price and current_price != last_price:
        notification.notify(
            title=f"{coin_id.upper()} Alert 🚀",
            message=f"Price Changed! New: ${current_price}",
            timeout=5
        )
        last_price = current_price
        
    time.sleep(check_interval)