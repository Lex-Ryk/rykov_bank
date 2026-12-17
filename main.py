from src.generators import filter_by_currency
from src.processing import filter_by_state, sort_by_date, process_bank_search
from src.reading_transactions import read_csv_file, read_excel_file
from src.utils import get_data_transactions


def obtain_info_transactions():
    """Функция для выбора пункта меню"""
    while True:
        user_input = input("""
Выберите необходимый пункт меню:
1. Получить информацию о транзакциях из JSON-файла
2. Получить информацию о транзакциях из CSV-файла
3. Получить информацию о транзакциях из XLSX-файла

Пользователь: """)

        match user_input:
            case '1':
                print('Программа: Для обработки выбран JSON-файл.')
                return get_data_transactions('data/operations.json')
            case '2':
                print('Программа: Для обработки выбран CSV-файл.')
                return read_csv_file('data/transactions.csv')
            case '3':
                print('Программа: Для обработки выбран XLSX-файл.')
                return read_excel_file('data/transactions_excel.xlsx')
            case _:
                print('Программа: Такого варианта нет')
                continue


def select_status_operations():
    """Функция для выбора статуса банковских операций"""
    while True:
        status_operation = input("""
Программа: Введите статус, по которому необходимо выполнить фильтрацию. 
Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING

Пользователь: """)
        match status_operation.lower():
            case 'executed':
                print('Программа: Операции отфильтрованы по статусу "EXECUTED"')
                return 'EXECUTED'
            case 'canceled':
                print('Программа: Операции отфильтрованы по статусу "CANCELED"')
                return 'CANCELED'
            case 'pending':
                print('Программа: Операции отфильтрованы по статусу "PENDING"')
                return 'PENDING'
            case _:
                print(f'Программа: Статус операции "{status_operation}" недоступен.')
                continue


def main():
    print('Программа: Привет! Добро пожаловать в программу работы с банковскими транзакциями.')
    transactions = obtain_info_transactions()
    status_operation = select_status_operations()

    filter_transactions = filter_by_state(transactions, status_operation)

    if input("""
Программа: Отсортировать операции по дате? Да/Нет

Пользователь: """).lower() == 'да':
        sort_data = input("""
Программа: Отсортировать по возрастанию или по убыванию? 

Пользователь: """)
        if sort_data.lower() == "по убыванию":
            revers = True
        else:
            revers = False
        filter_transactions = sort_by_date(filter_transactions, revers)

    if input("""
Программа: Выводить только рублевые транзакции? Да/Нет

Пользователь: """).lower() == 'да':
        filter_transactions = [transaction for transaction in filter_by_currency(filter_transactions, 'RUB')]

    if input("""
Программа: Отфильтровать список транзакций по определенному слову 
в описании? Да/Нет

Пользователь: """).lower() == 'да':
        search = input("""
Программа: Введите слово по которому хотите отфильтровать транзакции

Пользователь: """)
        filter_transactions =  process_bank_search(filter_transactions, search)

    print('Программа: Распечатываю итоговый список транзакций...')

    if filter_transactions:
        print(f"""
Программа:
Всего банковских операций в выборке: {len(filter_transactions)}

{filter_transactions}
""")

    else:
        print("""
Программа: Не найдено ни одной транзакции, подходящей под ваши
условия фильтрации
""")


if __name__ == '__main__':
    main()
