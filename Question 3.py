
order_amount = float(input("Enter order amount: "))
membership = input("Are you a member? (yes/no): ").strip().lower()
discount_percentage = 0
if order_amount < 0 or order_amount > 100000:
    print("Invalid Order Amount!")

elif membership != "yes" and membership != "no":
    print("Invalid Membership Status!")

else:
    
    if order_amount >= 5000:
        discount_percentage = 15

    elif order_amount >= 2000 and order_amount < 5000 and membership == "yes":
        discount_percentage = 10

    else:
        discount_percentage = 0
    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount
    print("\n----- Order Details -----")
    print("Original Amount: Rs.", order_amount)
    print("Discount Percentage:", discount_percentage, "%")
    print("Discount Amount: Rs.", discount_amount)
    print("Final Payable Amount: Rs.", final_amount)

    if discount_percentage > 0:
        print("Eligibility Status: Eligible for discount")
    else:
        print("Eligibility Status: Not eligible for discount")
