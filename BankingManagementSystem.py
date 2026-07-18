def deposit():
    global total_amount
    amount=int(input("Enter amount to be deposited:"))
    if amount>0:
        total_amount+=amount
        print(f"Deposited:₹{amount}/- | Balance:₹{total_amount}/-")
        history.append(f"Deposited:₹{amount}/- | Balance:₹{total_amount}/-")
    else:
        print("Invalid amount!")

def withdraw():
    global total_amount
    amount=int(input("Enter the amount to be withdrawn:"))
    Pin=int(input("Enter PIN:"))
    if Pin==current_pin:
        if amount>0 and amount<=total_amount:
            total_amount-=amount
            print(f"Withdrawn:₹{amount}/- | Balance:₹{total_amount}/-")
            history.append(f"Withdrawn:₹{amount}/- | Balance:₹{total_amount}/-")
        else:
            print("Insufficient balance!")
    else:
        print("Invalid PIN!")
    
    

def transfer():
    global total_amount
    amount=int(input("Enter the amount to be transferred:"))
    Pin=int(input("Enter PIN:"))
    if Pin==current_pin:
        if amount>0 and amount<=total_amount:
            total_amount-=amount
            print(f"Transferred:₹{amount}/- | Balance:₹{total_amount}/-")
            history.append(f"Transferred:₹{amount}/- | Balance:₹{total_amount}/-")
        else:
            print("Insufficient balance!")
    else:
        print("Invalid PIN!")

def balance():
    global total_amount
    Pin=int(input("Enter PIN:"))
    if Pin==current_pin:
        print(f"Your current balance:₹{total_amount}/-")
    else:
        print("Invalid PIN!")

def transaction_history():
    Pin=int(input("Enter PIN:"))
    if Pin==current_pin:
        if len(history)==0:
            print("No transactions yet!")
        else:
            for transaction in history:
                print(transaction)
    else:
        print("Invalid PIN!")

def change_pin():
    global current_pin
    global new_pin
    Pin=int(input(("Enter your current pin:")))
    if Pin==current_pin:
        new_pin=int(input("Enter new pin:"))
        if new_pin==current_pin:
            print("Your new pin cannot be same as old pin!")
        else:
            current_pin=new_pin
            print("Successfully changed!")
    else:
        print("Invalid PIN!")
    
    

def logout():
    print("Logged out!")

def opt(): 
        global choice
        print("-------BANK MENU-------")
        print("2.Deposit\n3.Withdraw\n4.Transfer\n5.Balance\n6.Transaction History\n7.Change Pin\n8.Logout")
        print("-----------------------")
        choice=int(input("Select any one(2-8):"))
        
        if choice==2:
            deposit()
        elif choice==3:
            withdraw()
        elif choice==4:
            transfer()
        elif choice==5:
            balance()
        elif choice==6:
            transaction_history()
        elif choice==7:
            change_pin()
        elif choice==8:
            logout()
        else:
            print("invalid selection")
    

total_amount=1000
history=[]

user="akshaya"
pas="akshaya123"
current_pin=3333
print("BANKING MANAGEMENT SYSTEM")
print("LOGIN")
username=input("Enter username:")
password=input("Enter password:")
if username==user and password==pas:
    print(f"Welcome! {username}")
    opt()
    while choice!=8:
        opt()
else:
    print("Incorrect username or password!")










