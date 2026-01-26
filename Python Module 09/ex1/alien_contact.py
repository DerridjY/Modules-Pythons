from pydantic import BaseModel, model_validator, Field, ValidationError
from datetime import datetime
from enum import Enum
from typing_extensions import Self
from typing import Optional


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def validator(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with AC")
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type == ContactType.telepathic \
           and self.witness_count < 3:
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) "
                             "require a received message")
        return self


def main():
    print("======================================")
    try:
        alien = AlienContact(contact_id="AC_2024_001",
                             timestamp=datetime.now(),
                             contact_type=ContactType.radio,
                             signal_strength=8.5,
                             location="Area 51, Nevada", duration_minutes=45,
                             witness_count=4,
                             message_received="'Greetings from Zeta Reticuli'")
        print("Valid contact report:")
        print(f"ID: {alien.contact_id}\n"
              f"Type: {alien.contact_type.value}\n"
              f"Timestamp: {alien.timestamp}\n"
              f"Location: {alien.signal_strength}/10\n"
              f"Duration: {alien.duration_minutes} minutes\n"
              f"Witnesses: {alien.witness_count}\n"
              f"Message: {alien.message_received}")
    except ValidationError as e:
        print(e)
    print("\n======================================")
    print("Expected validation error:")
    try:
        alien = AlienContact(contact_id="AC_2024_001",
                             timestamp=datetime.now(),
                             contact_type=ContactType.telepathic,
                             signal_strength=8.5,
                             location="Area 51, Nevada", duration_minutes=45,
                             witness_count=2,
                             message_received="'Greetings from Zeta Reticuli'")
        print(f"ID: {alien.contact_id}\n"
              f"Type: {alien.contact_type.value}\n"
              f"Timestamp: {alien.timestamp}\n"
              f"Location: {alien.signal_strength}/10\n"
              f"Duration: {alien.duration_minutes} minutes\n"
              f"Witnesses: {alien.witness_count}\n"
              f"Message: {alien.message_received}")
    except ValidationError as e:
        print(e)


if __name__ == "__main__":
    main()
