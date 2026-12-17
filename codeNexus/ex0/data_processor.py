from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self):
        self.storage = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        return self.storage.pop(0)


class NumericProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self.rank = 1
    
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        elif isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            for i in range(len(data)):
                if not isinstance(data[i], (int, float)):
                    return False
            return True
        return False
    
    def ingest(self, data: int | float | list[int | float]):
        if self.validate(data):
            if isinstance(data, (int, float)):
                self.storage.append((self.rank, str(data)))
                self.rank += 1
            else:
                for i in range(len(data)):
                    self.storage.append((self.rank, str(data[i])))
                    self.rank += 1
        else:
            raise TypeError("Type not supported")


class TextProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self.rank = 1
    
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for i in range(len(data)):
                if not isinstance(data[i], str):
                    return False
            return True
        else:
            return False
    
    def ingest(self, data:str | list[str]):
        if self.validate(data):
            if isinstance(data, str):
                self.storage.append((self.rank, data))
                self.rank += 1
            else:
                for i in range(len(data)):
                    self.storage.append((self.rank, data[i]))
                    self.rank += 1
        else:
            raise TypeError("Type not supported")


class LogProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self.rank = 1
    
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            keys = list(data.keys())
            values = list(data.values())
            for i in range(len(data.keys())):
                if not isinstance(keys[i], str) or not isinstance(values[i], str):
                    return False
            return True
        elif isinstance(data, list):
            for i in range(len(data)):
                for cle, valeur in data[i].items():
                    if not isinstance(cle, str) or not isinstance(valeur, str):
                        return False
            return True
        else:
            return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]):
        if self.validate(data):
            if isinstance(data, dict):
                formatted = f""
                for key, value in data.items():
                    formatted += value
                    self.storage.append((self.rank, formatted))
                    self.rank += 1
            else:
                for i in range(len(data)):
                    formatted = f""
                    for key, value in data[i].items():
                        formatted += value
                    self.storage.append((self.rank, formatted))
                    self.rank += 1
        else:
            return False


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': {numeric.validate("Hello")}")
    print(f"Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")
    except TypeError as e:
        print(f"Got exception: {e}")
    nbr_data = [1, 2, 3, 4, 5]
    print(f"Processing data: {nbr_data}")
    numeric.ingest(nbr_data)
    print(f"Extracting 3 values...")
    print(f"Numeric value 0: {numeric.output()[1]}")
    print(f"Numeric value 1: {numeric.output()[1]}")
    print(f"Numeric value 2: {numeric.output()[1]}")
    print()
    print("Testing Text Processor...")
    textprocessor = TextProcessor()
    print(f"Trying to validate input '42': {textprocessor.validate(42)}")
    text_data = ['Hello', 'Nexus', 'World']
    print(f"Processing data: {text_data}")
    textprocessor.ingest(text_data)
    print("Extracting 1 value...")
    print(f"Text value 0: {textprocessor.output()[1]}")
    print()
    print("Testing Log Processor...")
    logprocessor = LogProcessor()
    print(f"Trying to validate input 'Hello': {logprocessor.validate("Hello")}")
    log_data = [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    print(f"Processing data: {log_data}")
    logprocessor.ingest(log_data)
    print("Extracting 2 values...")
    print(f"Log entry 0: {logprocessor.output()[1]}")
    print(f"Log entry 1: {logprocessor.output()[1]}")
