import pytest
from reports.clickbait import ClickbaitReport

def test_clickbait_filtering():
    report = ClickbaitReport()
    data = [
        {'title': 'High CTR, Low retention', 'ctr': 20.0, 'retention_rate': 30.0},
        {'title': 'High CTR, High retention', 'ctr': 18.0, 'retention_rate': 50.0},
        {'title': 'Low CTR, Low retention', 'ctr': 10.0, 'retention_rate': 30.0},
        {'title': 'Borderline', 'ctr': 15.0, 'retention_rate': 40.0},
        {'title': 'Perfect clickbait', 'ctr': 25.0, 'retention_rate': 20.0},
    ]
    result = report.process(data)
    assert len(result) == 2
    assert result[0]['title'] == 'Perfect clickbait'
    assert result[1]['title'] == 'High CTR, Low retention'
    # Проверка сортировки по убыванию ctr
    assert result[0]['ctr'] > result[1]['ctr']

def test_clickbait_headers():
    report = ClickbaitReport()
    assert report.get_headers() == ['title', 'ctr', 'retention_rate']
    assert report.get_sort_key() == 'ctr'
