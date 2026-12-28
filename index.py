def add(a : int, b : int):
    return a+b


print (add(4,5))

print (add(40,15))
print (add(40,15))


def subtract(a : int , b: int):
    if (a < b ):
         return {"Num a must be greater then b "}
        
    return a - b

print(subtract(10,5))


def mutliplt(a : int , b : int):
    if (a < b ):
             return {"Num a must be greater then b "}
    return a * b

print(mutliplt(10, 10))
print(mutliplt(3,0))
print(mutliplt(0.1, 100))
print(mutliplt(100,1000))
