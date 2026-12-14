name="afzal vantiya"
age=30
monthlyfee=1500.87
plan_months = 6
city = "Ahmedabad"
is_active=True

print("Name:",name)
print("Age:",age)
print("Monthly Fee:",monthlyfee)
print("Plan Months: ",plan_months)
print("City:",city)
print("Active Member:",is_active)

totalfee=monthlyfee*plan_months
registration_fee = 500
amount_payable = totalfee + registration_fee

print("")
print("Fee Detail: ")
print("Total Fee: Rs.",totalfee)
print("Registration Fee: Rs.",registration_fee)
print("Amount Payable: Rs.",amount_payable)