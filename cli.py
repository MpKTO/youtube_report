import argparse
from tabulate import tabulate
from utils import read_csv_files
from reports.clickbait import ClickbaitReport

# Реестр доступных отчётов
REPORTS = {
    'clickbait': ClickbaitReport,
    # Здесь можно будет добавить новые отчёты
}

def main():
    parser = argparse.ArgumentParser(
        description="Генератор отчётов по метрикам видео YouTube"
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Список CSV-файлов с данными'
    )
    parser.add_argument(
        '--report',
        choices=REPORTS.keys(),
        required=True,
        help='Тип отчёта'
    )
    args = parser.parse_args()

    # 1. Чтение данных
    data = read_csv_files(args.files)
    if not data:
        print("Нет данных для обработки.")
        return

    # 2. Выбор отчёта
    report_class = REPORTS[args.report]
    report = report_class()

    # 3. Обработка
    result = report.process(data)

    # 4. Вывод
    if result:
        headers = report.get_headers()
        table = [[row[h] for h in headers] for row in result]
        print(tabulate(table, headers=headers, tablefmt='grid', floatfmt='.2f'))
    else:
        print("Нет записей, удовлетворяющих условиям отчёта.")

if __name__ == '__main__':
    main()
