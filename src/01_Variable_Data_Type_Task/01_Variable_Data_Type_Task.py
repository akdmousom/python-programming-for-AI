'''
Variables:

Variables are containers for storing data values.
__________________________________________________________________________________________

DATA TYPE: 

Built-in Data Types
In programming, data type is an important concept.

Variables can store data of different types, and different types can do different things.

'''

print("\nProgram Start Here")
print("____________________\n")

uName =input("Enter Your Name: ")
uAge = input("Enter Your Age: ")
uAddress = input("Enter Your Address: ")
uPhone = input("Enter Your Phone: ")

print(f"\n{uName}, {uAddress}, {uPhone}, {uAge}\n")

userInfo = {
    "userName": uName,
    "userAge": uAge,
    "userAddress": uAddress,
    "userPhone": uPhone,
}

print(userInfo)
print(f"Thank You {userInfo['userName']} You are {userInfo['userAge']} year's old.")


