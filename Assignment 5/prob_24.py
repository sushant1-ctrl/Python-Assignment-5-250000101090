# Question 24: Write a program to create a Contact Book using classes

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
    
    def display(self):
        print(f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}")

class ContactBook:
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, contact):
        self.contacts.append(contact)
        print(f"Added contact: {contact.name}")
    
    def search_contact(self, name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                return contact
        return None
    
    def display_all(self):
        print("\nAll Contacts:")
        for contact in self.contacts:
            contact.display()

# Test contact book
book = ContactBook()
book.add_contact(Contact("Alice", "123-456-7890", "alice@email.com"))
book.add_contact(Contact("Bob", "234-567-8901", "bob@email.com"))
book.display_all()

result = book.search_contact("Alice")
if result:
    print("\nSearch result:")
    result.display()
