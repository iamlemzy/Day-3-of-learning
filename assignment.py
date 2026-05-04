# using input function, cpitalize, count and using the if and elif function

user_name= input("Enter your user name:") .capitalize()
letter = "S"
print(user_name.startswith(letter))
print(user_name[0] == "S") # this output will give you false if the username does not begin with S

# using input to create nd count
name = input("Enter name:") .capitalize()
# password= len(input("Enter Password:")) # this input method is alternative
password= (input("Enter Password:"))
if len(password) < 6:
# if password < 6:   # if the len input is used then  len  should not be included in the if statement
    print(f"{name} your password is less than 6")
else:
    print(f"{name} you are welcome")


# using if and elif
your_house= input("Enter your house name:") .title()
if your_house == "Red":
    print("You came first")
elif your_house == "Yellow":
    print("You came second")
elif your_house == "Blue":
    print("You came third")
elif your_house == "Green":
    print("you came last")
else:
    print("Sorry invalid house name")

# work day 3 condition statement
username = input(" Enter your username: ")
if (username) .isalpha():
    print(f"{username} is valid")
else:
    print (f"{username} is an invalid username ")

password = input(" Enter your password:")
age = 2026 - int(input("Enter your year of birth:"))
if (age) >= 18:
    print(f"{username} you are an adult, welcome")
else:
    print(f"{username} try again when you are older")