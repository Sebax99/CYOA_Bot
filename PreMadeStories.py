class CurrentStory():
    def __init__(self):
        self.protagonist = ["", ""]
        self.description = ""
        self.genre = ""


class TemplateStory(CurrentStory):
    def __init__(self):
        self.protagonist = ["FirstName", "SecondName"]

        self.description = (
            f"{self.protagonist[0]} {self.protagonist[1]} is a adventurer."
        )

        self.genre = ["Comedy", "Adventure"]     