class Bank:
    bname="SBI"
    branch="khammam"
    ifsccode="sbin0123"
    minimum_balance=2000
    def __init__(self,name,accno,pan,phone,balance):
        self.name=name
        self.accno=accno
        self.pan=pan
        self.phone=phone
        self.balance=balance
    def deposit(self,depositamount):
        if depositamount>0:
            self.balance+=depositamount
            print("successfully deposited")
        else:
            print("invalid deposit")
    def withdraw(self,withdrawamount):
        if withdrawamount<=0:
            print("not valid")
        elif(self.balance-withdrawamount<Bank.minimum_balance):
            print("not valid")
        else:
            self.balance-=withdrawamount
            print("remaining balance: ",self.balance)
    def display(self):
        print(self.name,self.accno,self.pan,self.balance,self.phone)
    @classmethod
    def change_minbalance(cls,new_minbalance):
        if new_minbalance>0:
            cls.minimum_balance=new_minbalance
            print("updated minimum balance")
        else:
            print("invalid minimum balance")

c1=Bank("Sushma",675357,"seb2356",123456799,10000)
c2=Bank("sunitha",23536,"seb2357",324567990,20000)
c1.deposit(3000)
c1.withdraw(1000)
c1.display()

Bank.change_minbalance(1500)

c2.withdraw(2000)
c2.display()