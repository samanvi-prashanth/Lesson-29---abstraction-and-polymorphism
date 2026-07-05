from abc import ABC , abstractmethod
class hi(ABC) :
    def value(self,x) :
        print('Passed value/word :',x)
    @abstractmethod
    def task(self) :
        pass
class test(hi) :
    def task(self) :
        print('We are inside test class')
obj = test()
obj.task()
obj.value('Good')