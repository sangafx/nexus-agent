from typing import List
from .base import BaseMemory
from ..core.model import Message

class BufferMemory(BaseMemory):
    def __init__(self, limit: int = 100):
        self.messages: List[Message] = []
        self.limit = limit

    async def add(self, message: Message):
        self.messages.append(message)
        if len(self.messages) > self.limit:
            self.messages.pop(0)

    async def get_all(self) -> List[Message]:
        return self.messages

    async def clear(self):
        self.messages = []
