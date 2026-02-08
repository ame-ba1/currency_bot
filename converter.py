import json
import currencyapicom
import config

def currency_updater():
    client = currencyapicom.Client(config.API_KEY)
    result = client.latest()

    currencies = result['data']
    database = {}

    for currency, currency_rate in currencies.items():
        rate = currency_rate['value']
        database[currency] = rate


    save_currency(database)


def save_currency(database, filename="rates.json"):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(database, f, ensure_ascii=False, indent=2)



