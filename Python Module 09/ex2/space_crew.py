from pydantic import BaseModel, model_validator, Field, ValidationError
from datetime import datetime
from enum import Enum
from typing_extensions import Self
from typing import List


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validator(self) -> Self:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with M")
        captain = 0
        commander = 0
        for crew in self.crew:
            if crew.rank == Rank.captain:
                captain += 1
            if crew.rank == Rank.commander:
                commander += 1
        if captain == 0 and commander == 0:
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            number = 0
            for crew in self.crew:
                if crew.years_experience >= 5:
                    number += 1
            if number < len(self.crew) / 2:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")
        not_active = 0
        for crew in self.crew:
            if crew.is_active is False:
                not_active += 1
        if not_active > 0:
            raise ValueError("All crew members must be active")
        return self


def main():
    print("=========================================")
    try:
        print("Valid mission created:")
        crew1 = CrewMember(member_id="H_001", name="Hoel",
                           rank=Rank.commander,
                           age=23, specialization="C goat",
                           years_experience=6)
        crew2 = CrewMember(member_id="C_005", name="Carl",
                           rank=Rank.captain,
                           age=24, specialization="FizzBuzzEclair",
                           years_experience=5)
        crew3 = CrewMember(member_id="N_003", name="Nithomas",
                           rank=Rank.officer,
                           age=28, specialization="Baby goat",
                           years_experience=7)
        crew4 = CrewMember(member_id="Y_003", name="Ytennah",
                           rank=Rank.lieutenant,
                           age=29, specialization="Knife Master",
                           years_experience=7)
        mission = SpaceMission(mission_id="M2026_MARS",
                               mission_name="Mars Colony",
                               destination="Mars",
                               launch_date=datetime.now(),
                               duration_days=900,
                               crew=[crew1, crew2, crew3, crew4],
                               budget_millions=2500.0)
        print(f"Mission: {mission.mission_name}\n"
              f"ID: {mission.mission_id}\n"
              f"Destination: {mission.destination}\n"
              f"Launch date: {mission.launch_date}\n"
              f"Duration: {mission.duration_days}\n"
              f"Budget: {mission.budget_millions}\n"
              f"Crew members: \n\
- {crew1.name} ({crew1.rank.value}) - {crew1.specialization}\n"
              f"- {crew2.name} ({crew2.rank.value}) - {crew2.specialization}\n"
              f"- {crew3.name} ({crew3.rank.value}) - {crew3.specialization}\n"
              f"- {crew4.name} ({crew4.rank.value}) - {crew4.specialization}")
    except ValidationError as e:
        print(e)
    print("\n=========================================")
    print("Expected validation error:")
    try:
        print("Valid mission created:")
        crew1 = CrewMember(member_id="H_001", name="Hoel",
                           rank=Rank.cadet,
                           age=23, specialization="C goat",
                           years_experience=6)
        crew2 = CrewMember(member_id="C_005", name="Carl",
                           rank=Rank.cadet,
                           age=24, specialization="FizzBuzzEclair",
                           years_experience=5)
        crew3 = CrewMember(member_id="N_003", name="Nithomas",
                           rank=Rank.officer,
                           age=28, specialization="Baby goat",
                           years_experience=7)
        crew4 = CrewMember(member_id="Y_003", name="Ytennah",
                           rank=Rank.lieutenant,
                           age=29, specialization="Knife Master",
                           years_experience=7)
        mission = SpaceMission(mission_id="M2026_MARS",
                               mission_name="Mars Colony",
                               destination="Mars",
                               launch_date=datetime.now(),
                               duration_days=900,
                               crew=[crew1, crew2, crew3, crew4],
                               budget_millions=2500.0)
        print(f"Mission: {mission.mission_name}\n"
              f"ID: {mission.mission_id}\n"
              f"Destination: {mission.destination}\n"
              f"Launch date: {mission.launch_date}\n"
              f"Duration: {mission.duration_days}\n"
              f"Budget: {mission.budget_millions}\n"
              f"Crew members: \n\
- {crew1.name} ({crew1.rank.value}) - {crew1.specialization}\n"
              f"- {crew2.name} ({crew2.rank.value}) - {crew2.specialization}\n"
              f"- {crew3.name} ({crew3.rank.value}) - {crew3.specialization}\n"
              f"- {crew4.name} ({crew4.rank.value}) - {crew4.specialization}")
    except ValidationError as e:
        print(e)


if __name__ == "__main__":
    main()
