class Bank:
    IFSC = 'BANK098765'
    ROI = 0.07


    def __init__(self, name, accno, bal, pin, mobileno):
        self.name = name
        self.accno = accno
        self.bal = bal
        self.pin = pin
        self.mobileno = mobileno    


    def Details(self):
        print(f'Your Name : {self.name}')
        print(f'Your accno : {self.accno}')
        print(f'Your Phoneno : {self.mobileno}')


    def Deposite(self):
        if self.accno == int(input('Enter your Account No: ')) :
            amount = int(input('Enter how much you want to Deposite : ')) 
            if amount % 100 == 0:
                if  100 <= amount <= 50000:
                    self.bal += amount
                    print('Amount Deposited Successfully...........')
                    print(f'Available Balace is : {self.bal}')
                  
                else:
                    print('Enter b/w 100 to 50000')
            else:
                 print("Choose 100's only : ")
        else:
            print('Invalid Acccountno')         


    def Withdraw(self):
        attempts = 3
        while attempts > 0:
            print(f'Chances you left : {attempts}')
            if self.getpassword() == self.pin:
                amount = int(input('Enter how much you want to Withdraw : ')) 
                if amount <= self.bal :
                    if amount % 100 == 0:
                         if  100 <= amount <= 10000:
                            self.bal -= amount
                            print('Amount Debited Successfully...........')
                            print(f'Available Balace is : {self.bal}')
                            break
                         else:
                             print('Enter b/w 100 to 50000')
                    else:
                        print("Choose 100's only : ")  
                else:
                     print('Insufficient Funds')  
            else:
                print('Incorrect pin')  
                attempts -= 1   
        else:
            print('You reached your limit')   
            print("Try again after 24 hour's")   


    def CheckBal(self):
        attempts = 3
        while attempts > 0:
            print(f'Chances you left : {attempts}')
            if self.getpassword() == self.pin:
                print(f'Available Balance : {self.bal}')             
                break
            else:
                print('Incorrect pin')
        else:
            print('You reached your limit')   
            print("Try again after 24 hour's")   


    @classmethod
    def ChangeROI(cls):
        cls.ROI = 0.09


    @staticmethod
    def getpassword():
        password = int(input('Enter your 4-digit pin : '))
        return password

   


customer1 = Bank('John', 147852369, 19999, 1111, 99999999999)
customer2 = Bank('Doe', 369852147, 25999, 2222, 8888888888)
customer3 = Bank('Smith', 258741369, 20999, 3333, 7777777777)  
# customer1.Details()
# print(customer1.name)
# print(customer1.bal)
customer1.CheckBal()
# Bank.ChangeROI()
# print(customer1.ROI)
# customer1.Deposite()

