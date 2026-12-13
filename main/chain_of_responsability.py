from abc import ABC, abstractmethod


class Handler(ABC):
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    @abstractmethod
    def handle(self, soldiers):
        pass

    def pass_request(self, soldiers):
        if self.next_handler is not None:
            return self.next_handler.handle(soldiers)

        return "Запрос отклонён"


class Soldier(Handler):
    def handle(self, soldiers):
        if soldiers <= 5:
            return "Солдат одобрил запрос"

        return self.pass_request(soldiers)


class Captain(Handler):
    def handle(self, soldiers):
        if soldiers <= 20:
            return "Капитан одобрил запрос"

        return self.pass_request(soldiers)


class General(Handler):
    def handle(self, soldiers):
        if soldiers <= 100:
            return "Генерал одобрил запрос"

        return self.pass_request(soldiers)