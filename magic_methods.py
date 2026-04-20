#magic methods = Dunder methodes (Double Underscore) __method__, __int__, __str__, __len__, etc,eq
#               They are automatically called by many of Python's built-in operations
#              They  allow to define or customize the behavior of objects.


class Book:

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __eq__(self, other):
        if isinstance(other, Book):
            return self.pages == other.pages
        return NotImplemented
    
    def __lt__(self, other):
        return self.pages < other.pages
    
    def __gt__(self, other):
        return self.pages > other.pages
    
    def __add__(self, other):
        return f"{self.pages + other.pages} pages"
    
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "pages":
            return self.pages
        else:
            raise KeyError(f"Key {key} not found")
    

book1 = Book("Python 101", "Michael Driscoll", 200) 
book2 = Book("Python 101", "Michael Driscoll", 200)
book3 = Book("Python 201", "Michael Driscoll", 300)

 
print(book3) # __getitem__ method is called
 
 
