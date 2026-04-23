import csv
from typing import List, Dict, Any

def read_csv_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает несколько CSV-файлов и возвращает список словарей с данными.
    Ожидаются обязательные колонки: title, ctr, retention_rate.
    Строки с некорректными числовыми значениями пропускаются.
    """
    all_rows = []
    for path in file_paths:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                # Проверяем наличие нужных колонок
                required = {'title', 'ctr', 'retention_rate'}
                if not required.issubset(reader.fieldnames or []):
                    print(f"Предупреждение: в файле {path} отсутствуют нужные колонки. Пропускаем.")
                    continue

                for row in reader:
                    try:
                        # Приводим к float; если есть знак % — удаляем
                        ctr = float(row['ctr'].replace('%', '').strip())
                        retention = float(row['retention_rate'].replace('%', '').strip())
                        all_rows.append({
                            'title': row['title'].strip(),
                            'ctr': ctr,
                            'retention_rate': retention
                        })
                    except (ValueError, KeyError):
                        # Пропускаем строки с некорректными данными
                        continue
        except FileNotFoundError:
            print(f"Файл не найден: {path}")
        except Exception as e:
            print(f"Ошибка при чтении {path}: {e}")
    return all_rows
