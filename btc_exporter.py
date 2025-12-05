from prometheus_client import start_http_server, Summary, Gauge
import random
import time
import requests

# Создаем метрику для хранения цены BTC
btc_price = Gauge('btc_price_usd', 'Current price of Bitcoin in USD')

# Функция для получения цены BTC (здесь используем случайное число для примера)
def get_btc_price():
    response = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd')
    data = response.json()
    return data['bitcoin']['usd']

def collect_metrics():
    while True:
        # Получаем текущую цену BTC
        current_price = get_btc_price()
        
        # Устанавливаем значение метрики
        btc_price.set(current_price)
        
        # Ждем 10 секунд перед следующим обновлением
        time.sleep(60)

if __name__ == '__main__':
    # Запускаем HTTP сервер для Prometheus на порту 8000
    start_http_server(9999)
    
    # Запускаем сбор метрик в отдельном потоке
    collect_metrics()

