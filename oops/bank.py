class Bank:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

 
    def getBalance(self):
        return self.balance

    def deposit(self,amount):
        self.balance = self.balance + amount
        print(self.balance)

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance = self.balance - amount
        return self.balance

def main():
    b = Bank("Rohit",2000)
    print(b.getBalance())
    print(b.deposit(500))

if __name__ == "__main__":
    main()



    