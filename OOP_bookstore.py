############################# BOOKSTORE #############################

book_db = {}


class Book:
    def __init__(self, title, author, publisher, publication_date, category,
                 age_group, popularity, price):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.publication_date = publication_date
        self.category = category
        self.age_group = age_group
        self.popularity = popularity
        self.price = price


class Store:
    def __init__(self, name, phone, address, opening, closing, max_capacity,
                 default_discount):
        self.name = name
        self.phone = phone
        self.address = address
        self.opening = opening
        self.closing = closing
        self.current_capacity = 0
        self.max_capacity = max_capacity
        self.default_discount = default_discount

    def add_book(self, title, author, publisher, publication_date, category,
                 age_group, popularity, price, counts):
        if self.current_capacity < self.max_capacity:
            if price > 0:
                book_obj = Book(title, author, publisher, publication_date, category,
                                age_group, popularity, price)
                book_obj.counts = counts
                book_obj.discount = self.default_discount
                book_db.update({title: book_obj})
                self.current_capacity += counts
            else:
                return 'ERROR: Price is invalid'
        else:
            return 'ERROR: No available space left in the store.'

    def search(self, *args, **kwargs):
        result = []
        for book_name in args:
            book_obj = book_db.get(book_name)
            if book_obj is not None:
                if book_obj.counts > 0:
                    result.append(
                        f'{book_obj.title} with price of ${book_obj.price} '
                        f'is found, available copies are {book_obj.counts}.'
                    )
                else:
                    result.append(
                        f'{book_obj.title} is found, but it is NOT available right now.'
                    )
            else:
                result.append(f'{book_name} is NOT found.')
        for k, v in kwargs.items():
            pass
        return result

    def sell(self):
        pass

    def discount(self):
        pass

    def delivery(self):
        pass

    def remove_book(self):  # Optional
        pass

    def categorize_book(self):
        pass


####################################################################
parvin = Store('Parvin', '021-222', 'Tehran', '8AM', '10PM', 1000, 5)

parvin.add_book('learn python', 'reza', 'MFT', '2020', 'IT', '14+', 0, 50000, 20)
parvin.add_book('learn c++', 'amirali', 'SHU', '2025', 'IT', '20+', 0, 100000, 5)
parvin.add_book('advance Java', 'hadi', 'MFT', '2018', 'IT', '22+', 0, 20000, 10)

print(parvin.search('learn python', 'advance Javascrip'))
print(parvin.search(publisher='MFT', author='reza', age_group='20+'))
