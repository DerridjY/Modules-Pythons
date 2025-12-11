class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


if __name__ == "__main__":
    Rose = Plant("Rose", "25cm", "30 days old")
    Sunflower = Plant("Sunflower", "80cm", "45 days old")
    Cactus = Plant("Cactus", "15cm", "120 days old")
    print("=== Garden Plant Registry ===")
    print(f"{Rose.name }: {Rose.height}, {Rose.age}")
    print(f"{Sunflower.name }: {Sunflower.height}, {Sunflower.age}")
    print(f"{Cactus.name }: {Cactus.height}, {Cactus.age}")
