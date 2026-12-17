import pytest

from src.processing import (
    filter_by_state,
    sort_by_date, process_bank_search, process_bank_operations,
)


# Тестирование функции filter_by_state
@pytest.mark.parametrize(
    "state, expected",
    [
        (
            "EXECUTED",
            [
                {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
                {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
            ],
        ),
        (
            "CANCELED",
            [
                {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
                {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
            ],
        ),
    ],
)
def test_filter_by_state(data_dictionaries, state, expected):
    assert filter_by_state(data_dictionaries, state) == expected


def test_filter_by_state_without_state(data_dictionaries):
    assert filter_by_state(data_dictionaries, "an_unsuitable_value") == []


def test_filter_by_state_without_data():
    assert filter_by_state([]) == []


# Тестирование функции sort_by_date
def test_sort_by_date(data_dictionaries, data_dictionaries_sort_by_data_revers):
    assert sort_by_date(data_dictionaries) == data_dictionaries_sort_by_data_revers

    assert sort_by_date(data_dictionaries, False) == data_dictionaries_sort_by_data_revers[::-1]


def test_sort_by_date_with_same_date(
    data_dictionaries_with_same_date,
    data_dictionaries_sort_by_date_with_same_date,
    data_dictionaries_sort_by_date_with_same_date_revers,
):
    assert sort_by_date(data_dictionaries_with_same_date) == data_dictionaries_sort_by_date_with_same_date

    assert (
        sort_by_date(data_dictionaries_with_same_date, False) == data_dictionaries_sort_by_date_with_same_date_revers
    )


def test_process_bank_search():
    data = [
        {"id": 1, "description": "Перевод организации", "amount": 1000},
        {"id": 2, "description": "Оплата услуг связи", "amount": 500},
        {"id": 3, "description": "перевод со счета на счет", "amount": 300},
    ]
    result = process_bank_search(data, "перевод")
    assert len(result) == 2
    assert {t["id"] for t in result} == {1, 3}


def test_no_matches_returns():
    data = [
        {"id": 1, "description": "Оплата ЖКХ", "amount": 1500},
        {"id": 2, "description": "Покупка продуктов", "amount": 800},
    ]
    result = process_bank_search(data, "кредит")
    assert result == []


def test_handles_missing_description_key():
    data = [
        {"id": 1, "description": "Перевод контрагенту", "amount": 1200},
        {"id": 2, "amount": 900},  # нет description
        {"id": 3, "description": "", "amount": 0},
    ]
    result = process_bank_search(data, "перевод")
    assert len(result) == 1
    assert result[0]["id"] == 1


def test_special_characters_in_search_string():
    # проверяем, что re.escape корректно экранирует спецсимволы
    data = [
        {"id": 1, "description": "Оплата (аванс) 50%", "amount": 500},
        {"id": 2, "description": "Возврат средств", "amount": 300},
    ]
    result = process_bank_search(data, "(аванс) 50%")
    assert len(result) == 1
    assert result[0]["id"] == 1


def test_process_bank_operations_counts_categories():
    data = [
        {"description": "Перевод организации"},
        {"description": "Оплата ЖКХ"},
        {"description": "перевод со счета"},
    ]
    categories = [d['description'] for d in data]
    assert process_bank_operations(data, categories) == {"Перевод организации": 1, "Оплата ЖКХ": 1, "перевод со счета": 1}


def test_process_bank_operations_empty_category():
    data = [{"description": "Перевод"}]
    assert process_bank_operations(data, ["кредит"]) == {"кредит": 0}
