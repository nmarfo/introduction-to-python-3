# password.py

# Keep asking until the correct password is entered
while True:
    password = input("Enter the password: ")
    
    if password == "secret123":
        print("Access Granted!")
        break
    else:
        print("WRONG! Try Again!")
