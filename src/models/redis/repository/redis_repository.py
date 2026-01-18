from redis import Redis
from typing import Any, Union
from .interfaces.redis_repository import RedisRepositoryInterface

class RedisRepository(RedisRepositoryInterface):
    def __init__(self, redis_conn: Redis) -> None:
        self.__redis_conn = redis_conn

    def insert(self, key: str, value: Any) -> None:
        self.__redis_conn.set(key, value)

    def get_key(self, key: str) -> Union[str, None]:
        value = self.__redis_conn.get(key)
        if isinstance(value, bytes):
            return value.decode("utf-8")
        if value is not None:
            return str(value)
        return None

    def insert_hash(self, key: str, field: str, value: Any) -> None:
        self.__redis_conn.hset(key, field, value)

    def get_hash(self, key: str, field: str) -> Union[str, None]:
        value = self.__redis_conn.hget(key, field)
        if isinstance(value, bytes):
            return value.decode("utf-8")
        if value is not None:
            return str(value)
        return None

    def insert_ex(self, key: str, value: Any, ex: int) -> None:
        self.__redis_conn.set(key, value, ex=ex)

    def insert_hash_ex(self, key: str, field: str, value: Any, ex: int) -> None:
        self.__redis_conn.hset(key, field, value)
        self.__redis_conn.expire(key, ex)