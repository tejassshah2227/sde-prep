class Guest:
    def __init__(self, id, name, contact):
      self.id = id
      self.name = name
      self.contact = contact
      self.room_number = None
    
    def get_name(self):
        return self.name
    
    def get_id(self):
        return self.id
    
    def get_contact(self):
        return self.contact

    def get_room_number(self):
        return self.room_number