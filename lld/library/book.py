class Book:
    def __init__(self, id, title, publication):
        self._id = id
        self._title = title
        self._publication = publication
        self._is_available = True
        self.borrow_date = None
    
    @property
    def title(self):
        return self._title
    
    @property
    def id(self):
        return self._id
    
    @property
    def publication(self):
        return self._publication
    
    @property
    def is_available(self):
        return self._is_available
    
    
    def __repr__(self):
        # Provide a meaningful representation of the object
        return f"Book (name={self._id}, _title={self._title}, _publication={self._publication}, _is_available={self._is_available})"

    def __str__(self):
        # Provide a user-friendly string representation
        return f"Book (name={self._id}, _title={self._title}, _publication={self._publication}, _is_available={self._is_available})"
