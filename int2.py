age=int(input("Enter your age: "))

liscence=input("Do you have a driving liscence? (yes/no): ")

if age>=20:
    if liscence.lower()=="yes":
        print("You are eligible to drive.");
    else:
        print("You are not eligible to drive because you do not have a driving liscence.")

else:
    print("You are not eligible to drive because you are under 20 years old.")
