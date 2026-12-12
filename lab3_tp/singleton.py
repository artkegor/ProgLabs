import threading
from typing import Optional


class DatabaseConnection:
    _instance: Optional['DatabaseConnection'] = None
    _lock = threading.Lock()

    def __new__(cls) -> 'DatabaseConnection':
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        if not self._initialized:
            self.status: str = 'Отключено'
            self._initialized = True

    def connect(self) -> None:
        self.status = 'Подключено к БД'
        print('Соединение с базой данных установлено.')


if __name__ == '__main__':
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()

    db1.connect()

    print(f'Статус db2: {db2.status}')
    print(f'db1 и db2 - это один объект? {db1 is db2}')
