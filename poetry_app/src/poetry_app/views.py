from abc import ABC, abstractmethod
from adress_book import Record 
from typing import Iterable


class BaseView(ABC):

    @abstractmethod
    def show_message(self, text: str):
        pass

    @abstractmethod
    def show_contact(self, record: Record): 
        pass 

    @abstractmethod
    def show_contacts(self, records: Iterable[Record]):
        pass 

    @abstractmethod
    def show_help(self, commands: dict[str, str]):
        pass 


class ConsoleView(BaseView):
    def show_message(self, text: str):
        print(text)

    def show_contact(self, record: Record):
        print(str(record))

    def show_contacts(self, records: Iterable[Record]):
        for record in records:
            print(str(record))

    def show_help(self, commands: dict[str, str]):
        print("Available commands:")
        for command, description in commands.items():
            print(f"{command}: {description}")