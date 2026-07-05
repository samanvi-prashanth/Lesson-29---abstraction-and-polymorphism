from abc import ABC , abstractmethod
class animal(ABC) :
    @abstractmethod
    def move(self) :
        pass
class snake(animal) :
    def move(self) :
        print('I can glide')
class human(animal) :
    def move(self) :
        print('I can walk and run')
class cheetah(animal) :
    def move(self) :
        print('I can run really fast')
a = snake()
b = human()
c = cheetah()
for i in (a,b,c) :
    i.move()