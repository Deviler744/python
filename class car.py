class car:
    def _init_(self,make,year,color):
        self.make=make
        self.year=year
        self.color=color
a=input('enter which company is the car:')
b=int(input('enter which year is it made:'))
c=input('enter which color:')
car1=car(a,b,c)
print(car1.make,car1.year)
