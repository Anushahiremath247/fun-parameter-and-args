def outer():
    wish = "Panda Loves Pig"
    def inner():
        print("-" * 15)
        print(wish)
        print("-" * 15)
    return inner
f = outer()
f()