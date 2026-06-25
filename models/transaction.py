class Transaction:
    def __init__(self, user_id, book_id, issue_date, return_date, status):
        self.user_id = user_id
        self.book_id = book_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.status = status

    def to_list(self):
        return [
            self.user_id,
            self.book_id,
            self.issue_date,
            self.return_date,
            self.status
        ]