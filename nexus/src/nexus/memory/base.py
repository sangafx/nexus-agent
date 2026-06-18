from abc import ABC, abstractmethod
from typing import List
from ..core.model import Message

class BaseMemory(ABC):
    @abstractmethod
    async def add(self, message: Message):
        pass

    @abstractmethod
    async def get_all(self) -> List[Message]:
        pass

    @abstractmethod
    async def clear(self):
        pass
