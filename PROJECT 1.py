#ATM APPLICATION
#AMOUNT=100000
#CARD='c'
#pwd=1234
#INSERT THE CARD->c
#WELCOME DURGA
#ENTER THE PASSWORD->1234
#OPTIONS->1 bal
#2.withdraw
#your bal is->100000
#amount->20000
#remaining acc bal is ->80000

#code

amount = 100000
card = 'c'
pwd = 1234

insrt_card = input("Insert the card: ")
if insrt_card == card:
    print("WELCOME DURGA")
    password = int(input("Enter the password: "))
    if password == pwd:
        print("Options: 1. Check Balance  2. Withdraw")
        option = int(input("Choose option: "))
        
        if option == 1:
            print("Your balance is:", amount)
        
        elif option == 2:
            withdraw_amt = int(input("Enter amount to withdraw: "))
            if withdraw_amt <= amount:
                amount -= withdraw_amt   
                password = int(input("Re-enter the password: "))
                if password == pwd:
                    print("Remaining account balance is:", amount)
                else:
                    print("Incorrect password")
            else:
                print("Insufficient balance")
        else:
            print("Invalid option")
    else:
        print("Incorrect password")
else:
    print("Invalid card")
