from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def main():
    print("Space Station Data Validation"
          "========================================")
    try:
        print("Valid station created:")
        station = SpaceStation(station_id="ISS001",
                               name="International Space Station",
                               crew_size=6, power_level=85.5,
                               oxygen_level=92.3,
                               last_maintenance=datetime.now(),
                               notes="Add some shampoo to the shower")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size}")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Date: {station.last_maintenance}")
        if station.is_operational is True:
            print("Status: Operational")
        else:
            print("Status: Not operational")
    except ValidationError as e:
        print(f"{e}")
    print("\n========================================")
    print("Expected validation error:")
    try:
        station = SpaceStation(station_id="ISS001",
                               name="International Space Station",
                               crew_size=250, power_level=85.5,
                               oxygen_level=92.3,
                               last_maintenance=datetime.now(),
                               notes="Add some shampoo to the shower")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size}")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Date: {station.last_maintenance}")
        if station.is_operational is True:
            print("Status: Operational")
        else:
            print("Status: Not operational")
    except ValidationError as e:
        print(f"{e}")


if __name__ == "__main__":
    main()
