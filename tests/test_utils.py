import pytest
import tempfile
import csv
from utils import read_csv_files

def test_read_csv_valid():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'ctr', 'retention_rate'])
        writer.writeheader()
        writer.writerow({'title': 'Video 1', 'ctr': '20%', 'retention_rate': '30%'})
        writer.writerow({'title': 'Video 2', 'ctr': '5', 'retention_rate': '80'})
        f.flush()
        data = read_csv_files([f.name])
    assert len(data) == 2
    assert data[0]['title'] == 'Video 1'
    assert data[0]['ctr'] == 20.0
    assert data[0]['retention_rate'] == 30.0

def test_read_csv_missing_columns(capsys):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'views'])
        writer.writeheader()
        writer.writerow({'title': 'Video', 'views': '100'})
        f.flush()
        data = read_csv_files([f.name])
    captured = capsys.readouterr()
    assert "отсутствуют нужные колонки" in captured.out
    assert len(data) == 0

def test_read_csv_invalid_numbers():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'ctr', 'retention_rate'])
        writer.writeheader()
        writer.writerow({'title': 'Bad', 'ctr': 'N/A', 'retention_rate': '40'})
        writer.writerow({'title': 'Good', 'ctr': '10', 'retention_rate': '50'})
        f.flush()
        data = read_csv_files([f.name])
    assert len(data) == 1
    assert data[0]['title'] == 'Good'
