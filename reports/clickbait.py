from typing import List, Dict, Any
from .base import BaseReport

class ClickbaitReport(BaseReport):
    """
    Отчёт по кликбейтным видео: ctr > 15% и retention_rate < 40%.
    """

    def process(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        filtered = [
            row for row in data
            if row['ctr'] > 15 and row['retention_rate'] < 40
        ]
        # Сортируем по убыванию ctr
        filtered.sort(key=lambda x: x['ctr'], reverse=True)
        return filtered

    def get_headers(self) -> List[str]:
        return ['title', 'ctr', 'retention_rate']

    def get_sort_key(self) -> str:
        return 'ctr'
