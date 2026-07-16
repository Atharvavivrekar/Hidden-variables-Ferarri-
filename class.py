class Car:
    __height = 3
    def __init__(self,name,color,model):
        self.n = name
        self.c = color
        self.m = model
        self.__brand = "lambourginhi"
    
    def show_car(self):
        print(f"this is {self.n}, the color is {self.c}, the model is {self.m}")
        print(self.__height,self.__brand)

    def get_car(self,color):
        self.c = color
        print(self.n,self.c)
    
    #def get_car(self):
    #    print(self.n,self.c)

lambourginhi = Car("lambourginhi","red","SUV")
print(lambourginhi)
print(lambourginhi.m)
lambourginhi.show_car()
lambourginhi.get_car("green")
lambourginhi.c = "yellow"
lambourginhi.show_car()
#print(lambourginhi.__height)
lambourginhi.__brand = "Mercedes"
print(lambourginhi.__brand)


class Ferarri(Car):
    def __init__(self,name,color,model,fuel,brand,height):
        Car.__init__(self,name,color,model)
        self.f = fuel
        self.b = brand
        self.h = height
    
    def show_car(self):
        print(f"this is {self.n}, the color is {self.c}, the model is {self.m}, the fuel is {self.f}, the brand is {self.b}, and the height is {self.h}")
    
    #def get_car(self):
    #    print(self.f,self.b,self.h,self.c,self.m)

f = Ferarri("ferrari","Red","F11","gasoline","Ferrari","1.34 m")
f.show_car()
f.get_car("Yellow")
#f.get_car()