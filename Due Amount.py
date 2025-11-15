while True:
    bill=int(input("enter a bill amount"))
    if bill==0:
        print("exiting")
        break
    
    paid=input("if paid yes/no")
    if paid=="yes":
        print("bill already paid")
        break
    else:
        pay=int(input("enter the amount paid"))
        if bill-pay==0:
            print("paid")
            break
        elif bill-pay>0:
            print("due amount",bill-pay)
        elif bill-pay<0:
            print("you change is",pay-bill)
            break