"""
ONE pattern for every plug-in point: approval outcome handlers, posting rules, statement
providers, payment gateways, payout exporters, alert rules, invariants, state machines.
Adding a feature = write a class, register it. No if/elif chains anywhere.
"""
from typing import Dict, Generic, Iterator, TypeVar

T = TypeVar("T")


class Registry(Generic[T]):
    def __init__(self, name: str):
        self.name = name
        self._items: Dict[str, T] = {}

    def register(self, key, item: T) -> T:
        key = str(key)
        if key in self._items:
            raise KeyError(f"{self.name}: '{key}' is already registered.")
        self._items[key] = item
        return item

    def get(self, key) -> T:
        try:
            return self._items[str(key)]
        except KeyError:
            raise KeyError(f"{self.name}: nothing registered for '{key}'.") from None

    def find(self, key):
        return self._items.get(str(key))

    def keys(self):
        return list(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items.values())
