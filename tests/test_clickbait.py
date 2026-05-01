from reports import ClickbaitReport


# Стандартные данные
def test_clickbait_basic():
    data = [
        {"title": "A", "ctr": 20, "retention_rate": 30},
        {"title": "B", "ctr": 10, "retention_rate": 30},
        {"title": "C", "ctr": 25, "retention_rate": 20},
    ]

    report = ClickbaitReport()
    result = report.generate(data)

    assert len(result) == 2
    assert result[0]["title"] == "C"
    assert result[1]["title"] == "A"


# Нет подходящих данных
def test_clickbait_no_matches():
    data = [
        {"title": "A", "ctr": 10, "retention_rate": 50},
        {"title": "B", "ctr": 5, "retention_rate": 80},
    ]

    report = ClickbaitReport()
    result = report.generate(data)

    assert result == []


# 3. Граничные значения (не проходят)
def test_clickbait_edge_values():
    data = [
        {"title": "A", "ctr": 15, "retention_rate": 30},  # ctr == 15 → не подходит
        {"title": "B", "ctr": 20, "retention_rate": 40},  # retention == 40 → не подходит
    ]

    report = ClickbaitReport()
    result = report.generate(data)

    assert result == []


# Проверка сортировки
def test_clickbait_sorting():
    data = [
        {"title": "A", "ctr": 18, "retention_rate": 30},
        {"title": "B", "ctr": 25, "retention_rate": 20},
        {"title": "C", "ctr": 17, "retention_rate": 35},
    ]

    report = ClickbaitReport()
    result = report.generate(data)

    ctr_values = [item["ctr"] for item in result]

    assert ctr_values == sorted(ctr_values, reverse=True)


# Пустой список
def test_clickbait_empty_input():
    report = ClickbaitReport()
    result = report.generate([])

    assert result == []

# Проверка Base_report
def test_base_report_not_implemented():
    from reports import BaseReport
    import pytest

    report = BaseReport()

    with pytest.raises(NotImplementedError):
        report.generate([])