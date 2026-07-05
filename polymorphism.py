class India :
    def capital(self) :
        print('New Delhi is the capital')
    def language(self) :
        print('Hindi is most widely spoken language')
    def type(self) :
        print('India is developing')
class USA :
    def capital(self) :
        print('Wasington D.C is the capital')
    def language(self) :
        print('English is most widely spoken language')
    def type(self) :
        print('USA is developed')
obj_india = India()
obj_usa = USA()
for country in (obj_india,obj_usa) :
    country.capital()
    country.language()
    country.type()