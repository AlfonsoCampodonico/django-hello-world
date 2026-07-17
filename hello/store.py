"""A tiny thread-safe in-memory store for greetings.

There is no database in this showcase: greetings live in a dict for the life
of the process. A lock guards the id counter and dict so concurrent gunicorn
threads can't hand out the same id or corrupt the mapping.
"""

import threading


class GreetingStore:
    def __init__(self):
        self._lock = threading.Lock()
        self._items = {}
        self._next_id = 1
        # Seed a couple of greetings so the list endpoint is never empty.
        for text in ("Hello from Laravel Cloud", "¡Hola desde Laravel Cloud!"):
            self.create(text)

    def list(self):
        with self._lock:
            return [dict(item) for item in self._items.values()]

    def get(self, greeting_id):
        with self._lock:
            item = self._items.get(greeting_id)
            return dict(item) if item else None

    def create(self, text):
        with self._lock:
            greeting = {"id": self._next_id, "text": text}
            self._items[self._next_id] = greeting
            self._next_id += 1
            return dict(greeting)


# Module-level singleton shared across requests.
store = GreetingStore()
