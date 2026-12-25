class UniverseClass():
    
    size_in_light_years = '200 billion years' # class level attributes. not instance specific (like static in C#)

    def __init__(this, name, age = 5): # default values for parameters
        this.name = name
        this.age = age
        this.favoriteTeam = 'Indian Cricket Team'

    def printMethod(self): #functions defined inside of a class
        print(self.name)

class SolarSystem(UniverseClass): #inheritance
    def __init__(this, name, age):
        super().__init__(name, age)

    def printMethod(self): #override base class methods
        return super().printMethod()
    
    def __str__(self) -> str: #special or dunder methods
        return "This is our solar system"

    # __del__ /  __len__ where are these dunder (double underscore) methods
    # __add__ is for overload the + operator

# there is no abstract classes. But you enforce that with methods where you "raise" an error when called.
# pip is the package manager
# PyPi is a package repository
# pip install openpyxl --- Syntax for install packages



# __init__.py empty file to define a module


# what is the purpose of this
# if __name__ == "__main__":

# default values for the function paramters

# functions are objects that can be assigned to a variable
# pass in a function parameter
# del function deletes the reference but not the actual function

# @decorators to add functionality to an existing function @ prefix before the decorator function

