def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def arthematic_operation(f,x,y):
    return f(x,y)
sum = arthematic_operation(add,10,3)
subtract = arthematic_operation(subtract,10,3)
print(sum,subtract)
