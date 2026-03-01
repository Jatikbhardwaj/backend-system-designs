import uuid


class Guest:
    def __init__(self, name: str, email: str, phone: str):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.phone = phone

    def __repr__(self):
        return f"Guest(id={self.id}, name={self.name})"
