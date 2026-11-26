vehicle_type=input("enter the vehicle_type:")
hours=float(input("enter the hours parked:"))

if vehicle_type.lower()=="two wheeler":
    rate=20
elif vehicle_type.lower()=="four wheeler":
    rate=50
elif vehicle_type.lower()=="heavy vehicle":
    rate=100    
else:
    rate=0
if rate==0:
    print("invalid vehicle type entered")
else:        
    total_fee=rate*hours
    print("vehicle type:",vehicle_type)
    print("hours parked:",hours)
    print("total parking fee:RS.",total_fee)