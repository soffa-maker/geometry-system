from abc import ABC, abstractmethod

class Figure(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    @abstractmethod
    def to_dict(self) -> dict: ...