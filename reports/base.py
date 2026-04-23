from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseReport(ABC):
    """Абстрактный базовый класс для всех отчётов."""

    @abstractmethod
    def process(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Принимает список записей (словарей) и возвращает отфильтрованный
        и преобразованный список для вывода.
        """
        pass

    @abstractmethod
    def get_headers(self) -> List[str]:
        """Возвращает заголовки столбцов для вывода."""
        pass

    @abstractmethod
    def get_sort_key(self) -> str:
        """Возвращает имя поля, по которому сортируется результат (по убыванию)."""
        pass
