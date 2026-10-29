from datetime import datetime

from src import masks


def mask_account_card(info_card: str) -> str:
    """Функция обработки информации о карте или счете, которая возвращает ту же строку, но с замаскированными цифрами"""
    list_info_card = info_card.split()
    quantity_item_list = len(list_info_card)
    mask_info_card = ""

    # Если количество элементов списка соответствует формату карты (длина 2-3) или счет (длина 2),
    # то записываем в начало замаскированной строки элементы, которые не являются числами
    if quantity_item_list == 3 or quantity_item_list == 2:
        mask_info_card += " ".join(list_info_card[:-1])
    else:
        raise ValueError("Неверно введены данные карты или счёта!")

    # Если первый элемент это счёт, то работаем с функцией для чёта, иначе с функцией для карты
    if list_info_card[0] == "Счет":
        mask_info_card += " " + masks.get_mask_account(list_info_card[-1])
    else:
        mask_info_card += " " + masks.get_mask_card_number(list_info_card[-1])

    return mask_info_card


def get_date(date_string: str) -> str:
    """Функция форматирования даты в привычный формат"""

    if not date_string or not isinstance(date_string, str) or not date_string.strip():
        raise ValueError("Отсутствует или пустая строка с датой")

    dt_object = datetime.fromisoformat(date_string)

    return dt_object.strftime("%d.%m.%Y")
