# This program defines a PersonalInfo class to store and manage personal information for individuals. 
# It includes accessor and mutator methods for each attribute, as well as a method to display the information. 
# The program creates instances of PersonalInfo for the user and two friends, and displays their information.

# personal_info.py

class PersonalInfo:
    def __init__(self, name, address, age, phone):
        self.name = name
        self.address = address
        self.age = age
        self.phone = phone

    # Accessor methods
    def get_name(self):
        return self.name

    def get_address(self):
        return self.address

    def get_age(self):
        return self.age

    def get_phone(self):
        return self.phone

    # Mutator methods
    def set_name(self, name):
        self.name = name

    def set_address(self, address):
        self.address = address

    def set_age(self, age):
        self.age = age

    def set_phone(self, phone):
        self.phone = phone

    def display_info(self):
        print(f"Name: {self.name}, Address: {self.address}, Age: {self.age}, Phone: {self.phone}")

# Creating instances
my_info = PersonalInfo("Abby", "Apt6 building 3 Ocean Ave", 26, "123-456-7890")
friend1_info = PersonalInfo("John", "Apt3 building 1 Coney Island Ave", 30, "234-567-8901")
friend2_info = PersonalInfo("Mark", "Apt7 building 5 Kings Hwy", 27, "345-678-9012")

# Displaying information
my_info.display_info()
friend1_info.display_info()
friend2_info.display_info()
