# variable assignment
message = "Hello World!"
a = 5
b = 10
c = a / b

# dynamic typing
print(c)
c = type(c)
print(c)

# string concatenation
x = '3' + '2'
print (x)

# printing
print (message)
print(len(message))

# string slicing
print(message[-4])
print(message[3:-2])
print(message[3:])

# string steps
print(message[::2])

# hack to reverse string
print(message[::-1])

# split by whitespace
print(message.split())

# split by letter
print(message.split('l'))

# String interpolation by variable names
print("{v} says {message} to {e}".format(v = "Vivek", message = message, e = "everyone"))
print(f'Vivek says {message} to everyone using format string literal')

# interpolation by index. The index declaration can be implicit
print("{0} says {1} to {2}".format("Vivek", message, "everyone"))
print("{} says {} to {}".format("Vivek", message, "everyone"))

# python lists - ordered collection of objects
alist = ["hello", "world", 3, True]
print(alist[2:])

# lists can be concatenated like string
blist = ["vivek", "atiksh", 27, False]
clist = alist + blist
print(clist)

# lists are mutable but strings are not even though they behave the same way
clist[6] = 'usha'
clist[2] = 'abhishri'
print(clist)

# list.append() list.pop() list.sort() list.reverse()

# None == null

# dictionaries - unorderd list of key value pairs
ages = {'atiksh': 9, 'vivek': 445, 'abhishri': 5}
print(f'Abhishri is {ages["abhishri"]} years old')

# add new values or override existing value
ages["usha"] = 37
print(ages)

# nested complex objects
nested = {'k1':[5,1,3,7], 'k2':{'i1': ['a', 'b', 'cello']}}
print(nested['k2']['i1'][2].upper())

# tuples - similar to lists but are immutable
tu = (1, 2, 'three')

# tuple index() & count()

# sets unordered collection of unique elements. like a hashset in c#
a_set = set()
a_set.add(37)
a_set.add(27)

print(a_set)

# and, or, not - operators. similar to &&, ||, !
print (1 < 2 and 2 < 3)

# if, elif, else - statments, indentation is necessary
if blist[3]:
    print("hello")
else:
    print("hi")

# for loop
for item in a_set:
    print(item)

for item in message:
    print(item)

# _ is discard
for _ in tu:
    print('How many times?')

# tuple unpacking akin to c#
listOfTuples = [(1,2),(3,4),(5,6),(7,8),(9,10)]

for a,b in listOfTuples:
    print(a)
    print(b)

# when iterating through a dictionary, the default is keys
for item in ages:
    print(item) # prints keys only

for item in ages.items():
    print(item) #prints the actual key value pair

for key, value in ages.items(): # d.values() would give you a list of values
    print(f'{key} is {value} years old.') # using unpacking to get key and value


x = 0
while x < 5:
    print(x)
    x += 1 # compound assignment
else: # this is interesting. What is the purpose of this?
    print(f'{x} is not less than 5')

# break, continue, pass
# pass can be used as a placeholder. otherwise and empty iteration would throw an error
x = [1,2,3,4,5]
for item in x:
    pass

# generator functions - range
for num in range(1, 50, 5): # start, end, step
    print(num)

# enumerate function, returns a tuple of index and item

# zip function - stitches lists together, returns tuples

# in keyword for checking existence

# min / max functions work on lists

# importing libraries
from random import shuffle # shuffles a list
from random import randint # generates random intgers
print(f'Let us get a random number: {randint(1,100)}')


# input() function to get user input

# casting by calling the type function like int('90') / float('37.0')

# list comprehension: Shorthand to initilize a list from another
myname = 'Vivek Vihwal'
nameLike = [l for l in myname]
print(nameLike)

# generate a list of numbers using the range function
newList = [num for num in range(1,10)]
print(newList)

# inline operations
anotherList = [x**2 for x in range(1,11) if x % 2 == 0] # square is two *. 
print(anotherList)

# more complex functions
celcius = [21, 15, 45, 0]
fahrenheit = [((9/5) * temp + 32) for temp in celcius]
print(fahrenheit)

# help() function gives documentation

''' 
Multi line comments begin and end in three single quotes
'''

def say_hello_world(name = 'Atiksh'): #default values for the function
    return f'Hello {name}! What are doing?'

message  = say_hello_world('Vivek')
print(message)

message  = say_hello_world()
print(message)

# *args to pass a variable numbers of parameters, akin to params.
# **kwargs is an arbitrary dictionary (key value pairs)
def adder(*args):
    return sum(args)

print(adder(29,35,68,94))

# both can be passed at the same time
def some_func(*args, **kwargs):
    print('I would like {} {}'.format(args[3], kwargs['animal']))

some_func(10,20,30,50,fruit='oranges',food='pizzas', animal='unicorns')

# lambda functions -> map, filter
def square(num):
    return num**2 # power function

input_nums = [1,2,3,4,5]
for item in map(square, input_nums):
    print(item)

for item in map(lambda num: num**2, input_nums): #map with lambda expression
    print(item)

# list() what is this used for??
# L E G B rule for scoping
# global keyboard??

# isdigit() to validate a string contains numbers only

# import a module
from UniverseClass import UniverseClass

universe = UniverseClass('Milky Way', '2000 billion years')
universe.printMethod()

# try except else finally -> exception handling
try:
    print(__name__) # __main__
except TypeError: # catch specific errors
    print('there was an error :(')
except OSError:
    print('there is an OS error')
except:
    print('Catch all errors')
else:
    print('no errors!')
finally:
    print('this block of code would run irrespective')

# type casting -> int('200')

while True:
    try:
        result = int(input('Please give me a number '))
    except:
        print('Sorry not a number!')
        continue
    else:
        print(f'The cube of this number is {result**3}.')
        break

# pylint for unit testing

# generator functions are like 'yield return' iterator in c# -> range() is a generator
def cubes(n):
    for x in range(n):
        yield x**3

for x in cubes(10):
    print(x)

# next & iter functions
# item() returns an iterator on iterable objects like strings
# next() returns the next item from the iterator

# Collection modules -> Counter, defaultdict, namedtuple

# shutil -> shell utilities
# shutil.rmtree()
# shutil.move()
# open() to open a file

# import OS -> OS utilities
# os.listdir() -> list directories
# os.getcwd() -> current working directory
# os.unlink()
# os.rmdir()
# os.walk() -> Creates a iterator

# send2trash external module

# import datetime