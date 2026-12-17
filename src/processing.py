import re


def filter_by_state(list_dicts: list[dict[str, int | str]], state: str = "EXECUTED") -> list[dict[str, str | int]]:
    """Функция, которая отбирает из списка словарей только те, которые соответствуют указанному параметру state"""
    new_list_dicts = []

    for one_dict in list_dicts:
        if one_dict.get("state", '') == state:
            new_list_dicts.append(one_dict)

    return new_list_dicts


def sort_by_date(list_dicts: list[dict[str, int | str]], revers: bool = True) -> list[dict[str, str | int]]:
    """Функция сортировки списка словарей по дате"""
    sorted_list_dicts = sorted(list_dicts, key=lambda x: x["date"], reverse=revers)

    return sorted_list_dicts


def process_bank_search(data:list[dict], search:str) -> list[dict[str, str | int]]:
    """Функция, которая осуществляет поиск в списке по введенной строке"""

    pattern = re.compile(re.escape(search), re.IGNORECASE)
    result = []
    for transaction in data:
        description = transaction.get("description", "")
        if pattern.search(description):
            result.append(transaction)
    return result


def process_bank_operations(data:list[dict[str, str | int]], categories:list[str]) -> dict[str, int]:
    """Функция, которая возвращает количество операций по заданному списку категорий"""

    result = {}
    for search in categories:
        result[search] = len(process_bank_search(data, search))

    return result
