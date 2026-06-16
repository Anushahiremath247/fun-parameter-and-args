def outside():
    def inside():
        print("hiii")
    return inside
f = outside()
f()
