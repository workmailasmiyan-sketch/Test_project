import pytest
from main import read_csv_files


# 1. Валидный CSV
def test_valid_csv(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,20,30,100,10,5.0\n"
    )

    data, errors = read_csv_files([file])

    assert errors == 0
    assert len(data) == 1
    assert data[0]["ctr"] == 20.0


# 2. Несколько файлов
def test_multiple_files(tmp_path):
    f1 = tmp_path / "f1.csv"
    f2 = tmp_path / "f2.csv"

    content = (
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,20,30,100,10,5.0\n"
    )

    f1.write_text(content)
    f2.write_text(content)

    data, errors = read_csv_files([f1, f2])

    assert len(data) == 2
    assert errors == 0


# 3. Пустой файл (только заголовок)
def test_empty_file(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 0


# 4. Пустой title
def test_empty_title(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        ",20,30,100,10,5.0\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 1


# 5. title из пробелов
def test_title_spaces(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "   ,20,30,100,10,5.0\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 1


# 6. Пустое числовое поле
def test_empty_numeric_field(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,,30,100,10,5.0\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 1


# 7. Неполная строка (None значения)
def test_missing_values(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 1


# 8. Неверный тип (abc вместо числа)
def test_invalid_number(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "video,abc,30,100,10,5.0\n"
    )

    data, errors = read_csv_files([file])

    assert data == []
    assert errors == 1


# 9. Неверная структура CSV
def test_invalid_structure(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
        "title,ctr\n"
        "video,20\n"
    )

    with pytest.raises(ValueError):
        read_csv_files([file])


# 10. Файл не существует
def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_csv_files(["no_file.csv"])

# 11. Отсутствует заголовок CSV
def test_reader_no_header(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text("")

    from main import read_csv_files
    import pytest

    with pytest.raises(ValueError) as e:
        read_csv_files([file])

    assert "отсутствует заголовок CSV" in str(e.value)

def test_reader_os_error(monkeypatch):
    from main import read_csv_files

    monkeypatch.setattr("os.path.isfile", lambda x: True)

    def mock_open(*args, **kwargs):
        raise OSError("boom")

    monkeypatch.setattr("builtins.open", mock_open)

    import pytest

    with pytest.raises(RuntimeError) as e:
        read_csv_files(["fake.csv"])

    assert "Ошибка чтения файла" in str(e.value)