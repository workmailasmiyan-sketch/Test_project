import sys
import pytest
from main import main


# Успешный запуск
def test_main_success(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,20,30,100,10,5.0\n"
    )

    sys.argv = ["main.py", "--files", str(file), "--report", "clickbait"]

    main()

    captured = capsys.readouterr()

    assert "REPORT: clickbait" in captured.out
    assert "video" in captured.out


# Нет данных (не прошли фильтр)
def test_main_no_result(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,10,50,100,10,5.0\n"
    )

    sys.argv = ["main.py", "--files", str(file)]

    main()

    captured = capsys.readouterr()

    assert "Нет данных для отображения" in captured.out


# Все строки битые
def test_main_all_invalid(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,,30,100,10,5.0\n"
    )

    sys.argv = ["main.py", "--files", str(file)]

    main()

    captured = capsys.readouterr()

    assert "Нет данных" in captured.out


# Неизвестный отчёт
def test_main_unknown_report(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,20,30,100,10,5.0\n"
    )

    sys.argv = ["main.py", "--files", str(file), "--report", "unknown"]

    main()

    captured = capsys.readouterr()

    assert "Неизвестный отчёт" in captured.out


# Файл не существует
def test_main_file_not_found(capsys):
    sys.argv = ["main.py", "--files", "no_file.csv"]

    main()

    captured = capsys.readouterr()

    assert "Файл не найден" in captured.out


# Неверная структура CSV
def test_main_invalid_structure(tmp_path, capsys):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr\n"
        "video,20\n"
    )

    sys.argv = ["main.py", "--files", str(file)]

    main()

    captured = capsys.readouterr()

    assert "неверная структура CSV" in captured.out