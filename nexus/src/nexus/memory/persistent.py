import json
import os
from typing import List
from .base import BaseMemory
from ..core.model import Message

class JSONMemory(BaseMemory):
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.messages: List[Message] = []
        self._load()

    def _load(self):
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r') as f:
                    data = json.load(f)
                    self.messages = [Message(**m) for m in data]
            except Exception:
                self.messages = []

    def _save(self):
        try:
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            with open(self.file_path, 'w') as f:
                json.dump([m.model_dump(exclude_none=True) for m in self.messages], f, indent=2)
        except Exception:
            pass

    async def add(self, message: Message):
        self.messages.append(message)
        self._save()

    async def get_all(self) -> List[Message]:
        return self.messages

    async def clear(self):
        self.messages = []
        self._save()
