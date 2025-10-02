import requests

URL = "https://api.privatbank.ua/p24api/pubinfo?json&exchange&coursid=5"

def get_currency():
    """Отримуємо курси валют з API ПриватБанку"""
    try:
        respone = requests.get(URL)
        respone.raise_for_status()
        data = respone.json()
        return data
    except requests.exceptions.RequestException as e:
        print("Помилка під час отримання данних", e)
        return []
    
def show_currency(data):
     """Виводимо курс валют"""
     print("\n=== Курс валют (PrivatBank) ===")

     for item in data:
         ccy = item["ccy"]
         base = item["base_ccy"]
         buy = item["buy"]
         sale = item["sale"]
         print(f"{ccy}/{base}: Купівля: {buy} Продаж: {sale}")

def main():
    data = get_currency()
    if data:
        show_currency(data)

if __name__ == "__main__":
    main()