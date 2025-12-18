from enum import Enum
class OperationType(Enum):
    line_added = 1
    line_modified = 2
    line_deleted = 3
    line_selection = 4
class Operation():
    def __init__(self,data, to ,till, opr:OperationType = None) -> None:
        self.data = data
        self.till = till
        self.to = to
        self.opr = opr

    def __str__(self) -> str:
        return f"[{self.data},{self.to},{self.till},{self.opr}]"