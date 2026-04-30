class Guest:
    def __init__(self, name, email, phone, attending):
        self.name = name
        self.email = email
        self.phone = phone
        self.attending = attending

    def __str__(self):
        return f"Guest(name={self.name}, email={self.email}, attending={self.attending})"