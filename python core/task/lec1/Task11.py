name=input("Enter emp name :")
salary=int(input("Enter Salary :"))
HRA=int(input("Enter house allowance :"))
DA=int(input("Enter da :"))

gross=salary+HRA+DA

print("The gross salary of {} is {}".format(name,gross))