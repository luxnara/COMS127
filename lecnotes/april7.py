#classes and objects


#What is the problem ?
#The problem is, in the past, programs had to store data in many seperate variables
#However, in a more advanced program, such as a video game, we often have many things grouped together
#For example, a spaceship has an x position, y position, speed, a way to draw itself, etc.
#a class let us bundle a lot of related information together 

#What is a class?
#A class, is like a blueprint for an objects that exists in reality 
#An object, by contrast, is the thing made from the blueprint
#For example, there may be only one blueprint for a car, but many cars can be made from that blueprint
#A class describes what an object knows and what it can do 

#a simple example

class Cat:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def meow(self):
        print(self.name, "says meow!")
# here __init__ is similar to the idea of __name__
#it is a variable name that Phyton itself has 'baked into the cake'
#we dont make it ourselves
#this is where we initialize all of our 'instance variables'
#'self is a very important concept'
#'self' means: " the specific object we are working with right now"

#why do we write self.name?
#because each object has its own values
#c1.name is "Tom"
#c2.name is "Jerry"
#if we just wrote 'name' pyhton would look for a normal local variable, not the data stored in the ...
#Here, self.name means 'the name stored inside this particular object'
#important 'self' talking points (for you friends)

#'self' is not a keyword
#However, do not 


def main():
    c1 = Cat("Tom", 39)
    c2 = Cat("Jerry", 2)
     
    c1.meow()
    c2.meow()

