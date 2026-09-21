#ATM PROJECT
#ask the user for input
balance=int(input("enter a your current account balance amount: "))
print(f"the balance amount is: {balance}")

def deposit_amount():         #defining
    global balance            #update global 
    amount=balance+1000
    print(f"your total amount is:{amount}")

def withdraw_amount():
    global balance
    amount=balance-500
    print(f"your remaining amount is:{amount}")

print("=====Welcome to ATM users for money usage or transfer=====")
print("1.select deposit amount option!!")
print("2.select withdraw amount option!!")

choice=int(input("enter choice for atm users:"))
if choice==1:
    deposit_amount()
elif choice==2:
    withdraw_amount()
else:
    print("invalid atm choices!!")

    
