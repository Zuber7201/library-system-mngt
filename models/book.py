class Book:
    def __init__(self, book_id, title, author, total):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total = int(total)

    def to_list(self):
        return [self.book_id, self.title, self.author, self.total]