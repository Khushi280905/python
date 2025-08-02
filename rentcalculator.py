##input we need from the user
##rent, total food ordered, electricity units spent, charge per unit

##output required
##total amount to be paid

rent= float(input("Enter your hostel/ flat rent- "))
food= float(input("Enter amount of food ordered- "))
electricity= float(input("Enter total electricity spent- "))
charge_per_unit= float(input("enter charge per unit- "))
persons=int(input(" No. of persons living- "))

total_bill= electricity*charge_per_unit

output= (food+rent+total_bill)//persons

print("Each person will pay= ", output)