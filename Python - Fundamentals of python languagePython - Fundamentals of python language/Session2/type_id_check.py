fee=12000
rate=4.34
gymname="Powerflex"
is_open = True
workouts = ["Cardio", "Yoga", "Weight Training"]
trainer = {"name": "Rahul Patel","age": 25}

print("Fee Type:", type(fee))
print("Rate Type:", type(rate))
print("Gym Name Type:", type(gymname))
print("Open Flag Type:", type(is_open))
print("Workouts Type:", type(workouts))
print("Trainer Type:", type(trainer))

fee_copy = fee

print("\nBefore Changing Value:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

fee_copy = 2000

print("\nAfter Changing Value:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

print("Fee:", fee)
print("Fee Copy:", fee_copy)