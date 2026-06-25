class User:
    def __init__(self, user_id, name, gmail):
        self.user_id = user_id
        self.name = name
        self.gmail = gmail

    def to_list(self):
        return [self.user_id, self.name, self.gmail]