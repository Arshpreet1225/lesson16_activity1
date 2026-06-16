def calculate_bill(bill_amount,tip_perc):
    total=bill_amount+(bill_amount*tip_perc)/100
    print("your total amount is",total)
a=int(input("enter your bill amount:"))
b=int(input("enter your tip percentage:"))
calculate_bill(a,b)