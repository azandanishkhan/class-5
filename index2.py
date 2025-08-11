real_amount = float(input("Please Enter the Actual Price: "))
sale_amount = float(input("Please Enter the sale price: "))

if real_amount < sale_amount :
    print("the profit is : ", sale_amount - real_amount)

else :
    print("no profit!!!")