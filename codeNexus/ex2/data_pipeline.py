from abc import ABC, abstractmethod
from typing import Any, Protocol
import json


class DataProcessor(ABC):
    def __init__(self):
        self.storage = []
        self.total_processed = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        return self.storage.pop(0)

    def get_stats(self) -> str:
        return (f"total {self.total_processed} items processed,"
                f" remaining {len(self.storage)} on processor")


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
                if isinstance(data, bool):
                    return False
                if not isinstance(data[i], (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]):
        if self.validate(data):
            if isinstance(data, (int, float)):
                self.storage.append((self.rank, str(data)))
                self.rank += 1
                self.total_processed += 1
            else:
                for i in range(len(data)):
                    self.storage.append((self.rank, str(data[i])))
                    self.rank += 1
                    self.total_processed += 1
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
                self.total_processed += 1
            else:
                for i in range(len(data)):
                    self.storage.append((self.rank, data[i]))
                    self.rank += 1
                    self.total_processed += 1
        else:
            raise TypeError("Type not supported")


class LogProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self.rank = 1

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
                if key != "log_level" and key != "log_message":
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
            items = [data] if isinstance(data, dict) else data
            for i in range(len(items)):
                formatted = f"{items[i]['log_level']}: {items[i]['log_message']}"
                self.storage.append((self.rank, formatted))
                self.rank += 1
                self.total_processed += 1
        else:
            return False


class DataStream():
    def __init__(self):
        self.processors = []

    def register_processor(self, proc: DataProcessor) -> None:
        if isinstance(proc, DataProcessor):
            self.processors.append(proc)
        else:
            print("Invalid processor")

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            processed = False
            for processor in self.processors:
                if processor.validate(element):
                    processor.ingest(element)
                    processed = True
                    break
            if not processed:
                print(f"DataStream error - Can't process element in stream: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
        else:
            for processor in self.processors:
                if isinstance(processor, NumericProcessor):
                    print(f"Numeric Processor: {processor.get_stats()}")
                elif isinstance(processor, TextProcessor):
                    print(f"Text Processor: {processor.get_stats()}")
                elif isinstance(processor, LogProcessor):
                    print(f"Log Processor: {processor.get_stats()}")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self.processor:
            collections = []
            for _ in range(nb):
                try:
                    element = processor.output()
                    collections.append(element)
                except IndexError as e:
                    break
            plugin.process_output(collections)



class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        formatted = {f"item_{rank}": str(value) for rank, value in data}
        json_output = json.dumps(formatted, indent=4)
        print("JSON Output:")
        print(json_output)


