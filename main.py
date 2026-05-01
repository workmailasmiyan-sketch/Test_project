import argparse
import csv
from tabulate import tabulate
from reports import REPORTS
import os

# Чтение CSV 
def read_csv_files(file_paths):
    rows = []
    errors = 0
    numeric_fields = {
        "ctr": float,
        "retention_rate": float,
        "views": int,
        "likes": int,
        "avg_watch_time": float,
    }
    required_fields = set(numeric_fields.keys()) | {"title"}

    for path in file_paths:
        if not os.path.isfile(path):
            raise FileNotFoundError(f"Файл не найден: {path}")

        try:
            with open(path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                if reader.fieldnames is None:
                    raise ValueError(f"{path}: отсутствует заголовок CSV")
                
                if set(reader.fieldnames) != required_fields:
                    raise ValueError(
                        f"{path}: неверная структура CSV.\n"
                        f"Ожидается: {required_fields}\n"
                        f"Получено: {set(reader.fieldnames)}")

                for i, row in enumerate(reader, start=2):
                    try:
                        # проверка title
                        if not row.get("title") or row["title"].strip() == "":
                            raise ValueError("пустой title")

                        # приведение числовых полей
                        for field, cast in numeric_fields.items():
                            value = row[field]
                            if value is None or str(value).strip() == "":
                                raise ValueError(f"пустое значение в поле {field}")
                            row[field] = cast(value)
                    
                    except (ValueError, TypeError) as e:
                        print(f"Ошибка в строке {i} файла {path}: {e}")
                        errors += 1
                        continue

                    rows.append(row)

        except OSError as e:
            raise RuntimeError(f"Ошибка чтения файла {path}: {e}")

    if errors:
        print(f"\nПропущено строк с ошибками: {errors}\n")

    return rows, errors


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="CSV файлы")

    parser.add_argument(
        "--report",
        default="clickbait",
        help=f"Тип отчёта. Доступные: {', '.join(REPORTS.keys())}")

    args = parser.parse_args()

    try:
        data, errors = read_csv_files(args.files)

        report_class = REPORTS.get(args.report)
        if report_class is None:
            raise ValueError(
                f"Неизвестный отчёт: {args.report}. Доступные: {', '.join(REPORTS.keys())}"
            )

        report = report_class()
        result = report.generate(data)

        if not result:
            if errors > 0:
                print("Нет данных: все строки содержали ошибки или не прошли фильтр")
            else:
                print("Нет данных для отображения")
            return

        print(f"\n============================ REPORT: {args.report} ===============================\n")    
        print(tabulate(result, headers="keys", tablefmt="grid"))

    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":# pragma: no cover
    main()