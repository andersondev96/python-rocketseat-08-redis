import sqlite3
from sqlite3 import Connection as SqliteConnection
from typing import Union

class SqliteConnectionHandle:
    def __init__(self) -> None:
        self.__connection_string = "storage.db"
        self.__conn = None

    def connect(self) -> SqliteConnection:
        conn = sqlite3.connect(
            self.__connection_string,
            check_same_thread=False
        )
        self.__conn = conn
        return conn

    def get_connection(self) -> Union[SqliteConnection, None]:
        return self.__conn