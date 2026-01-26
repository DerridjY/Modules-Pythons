from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, list):
            raise ValueError("Expected a list")
        for dat in data:
            if not isinstance(dat, (int, float)):
                raise ValueError("Non validation: Non Numeric data")
        return True

    def process(self, data: Any) -> str:
        self.validate(data)
        count = len(data)
        summ = sum(data)
        avg = summ / count
        result = f"Processed {count} numeric values, sum={summ}, avg={avg}"
        return self.format_output(result)

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, str):
            raise ValueError("Non validation: Non text data")
        return True

    def process(self, data: Any) -> str:
        self.validate(data)
        count = len(data)
        words = data.split()
        nbrw = len(words)
        result = f"Processed text: {count} characters, {nbrw} words"
        return self.format_output(result)

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, str):
            raise ValueError("Non validation: Non text data")
        if data != "ERROR" and data != "INFO":
            raise ValueError("Print only ERROR or INFO")
        return True

    def process(self, data: Any) -> str:
        self.validate(data)
        if data == "ERROR":
            result = "[ALERT] ERROR level detected: Connection timeout"
        if data == "INFO":
            result = "[INFO] INFO level detected: System ready"
        return self.format_output(result)

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


def main():
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    num = NumericProcessor()
    data_num = [1, 2, 3, 4, 5]
    try:
        result = num.process(data_num)
        print(f"Processing data: {data_num}")
        print("Validation: Numeric data verified")
        print(result)
    except ValueError as e:
        print(f"{e}")
    print("\nInitializing Text Processor...")
    text = TextProcessor()
    string = "Hello to the Nexus World"
    try:
        result = text.process(string)
        print(f"Processing data: {string}")
        print("Validation: Text data verified")
        print(result)
    except ValueError as e:
        print(f"{e}")
    print("\nInitializing Log Processor...")
    log = LogProcessor()
    log_text = "ERROR"
    try:
        result = log.process(log_text)
        if log_text == "ERROR":
            print("Processing data: 'ERROR: Connection timeout'")
            print("Validation: Log entry verified")
        if log_text == "INFO":
            print("Processing data: System ready")
            print("Validation: Log entry verified")
        print(result)
    except ValueError as e:
        print(f"{e}")
    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    numdat = [2, 2, 2]
    text_dat = "Hello Worlds"
    log_dat = "INFO"
    try:
        result1 = num.process(numdat)
        print(f"Result 1: {result1}")
    except ValueError as e:
        print(f"{e}")
    try:
        result2 = text.process(text_dat)
        print(f"Result 2: {result2}")
    except ValueError as e:
        print(f"{e}")
    try:
        result3 = log.process(log_dat)
        print(f"Result 3: {result3}")
    except ValueError as e:
        print(f"{e}")
    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
