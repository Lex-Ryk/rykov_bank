from unicodedata import category

from src.processing import process_bank_search, process_bank_operations

data_transactions = [
  {
    "id": 441945886,
    "state": "EXECUTED",
    "date": "2019-08-26T10:50:58.294041",
    "operationAmount": {
      "amount": "31957.58",
      "currency": {
        "name": "руб.",
        "code": "RUB"
      }
    },
    "description": "Перевод организации",
    "from": "Maestro 1596837868705199",
    "to": "Счет 64686473678894779589"
  },
  {
    "id": 41428829,
    "state": "EXECUTED",
    "date": "2019-07-03T18:35:29.512364",
    "operationAmount": {
      "amount": "8221.37",
      "currency": {
        "name": "USD",
        "code": "USD"
      }
    },
    "description": "Перевод организации",
    "from": "MasterCard 7158300734726758",
    "to": "Счет 35383033474447895560"
  },
    {
    "id": 43429,
    "state": "EXECUTED",
    "date": "2020-07-03T18:35:29.512364",
    "operationAmount": {
      "amount": "822.3",
      "currency": {
        "name": "RUB",
        "code": "RUB"
      }
    },
    "description": "Оплата",
    "from": "MasterCard 456780734726758",
    "to": "Счет 345678474447895560"
  }
]

def main():
    categories = [data_transaction['description'] for data_transaction in data_transactions]
    print(process_bank_operations(data_transactions, categories))


if __name__ == '__main__':
    main()
