from typing import Iterator, Optional
from models import Cat
from abc import ABC, abstractmethod
import csv
from contextlib import contextmanager

class CatDatabase(ABC):
    @abstractmethod
    def get_all(self) -> list[Cat]:
        pass
    
    @abstractmethod
    def get_by_id(self, id: int) -> Optional[Cat]:
        pass 
    
    @abstractmethod
    def add_cat(self, cat: Cat) -> None:
        pass

class ListCatDatabase(CatDatabase): 
    def __init__(self, cats: list[Cat]):
        self._cats = cats
        
    def get_all(self) -> list[Cat]:
        return self._cats
        
    def get_by_id(self, id: int) -> Optional[Cat]: 
        for cat in self._cats: 
            if cat.id == id:
                return cat
        return None

class CsvCatDatabase(CatDatabase):
    def __init__(self, file_path: str = "cats.csv"):
        self._path = file_path
    
    @staticmethod
    def _row_to_cat(row: dict) -> Cat:
        return Cat(
             id=int(row["id"]),
             name=row["name"],
             photo=row["photo"],
             age=int(row["age"]) 
        )
        
    @contextmanager
    def _create_reader(self) -> Iterator[csv.DictReader]:
        with open(self._path, newline='', encoding="utf-8") as csvfile:
            yield csv.DictReader(csvfile, delimiter=",")
    
    def get_all(self) -> list[Cat]:
        cats = []
        with self._create_reader() as reader:
            for row in reader:
                cats.append(self._row_to_cat(row))
        return cats        
    
    def get_by_id(self, id: int) -> Optional[Cat]:
        with self._create_reader() as reader:
            for row in reader:
                if int(row["id"]) == id: 
                    return self._row_to_cat(row)
        return None
                
    def add_cat(self, cat: Cat) -> None:
        with open(self._path, "a", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "photo", "age"])
            writer.writerow({"id": cat.id, "name": cat.name, "photo": cat.photo, "age": cat.age})
    
def load_database() -> CatDatabase:
    return CsvCatDatabase()
