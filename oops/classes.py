# python classes implementation 

class Person:
    def __init__(self,name):
        self.name = name

    def getName(self):
        return self.name

def main():
    p = Person("John")
    print(p.getName())

if __name__ == "__main__":
    main()