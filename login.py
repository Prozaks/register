
menu = '''
*-----------------------------------*
|               Welcome!           |
|__________________________________|
| commands;                        |
|__________________________________|
|"login" to login                  |
|__________________________________||
|"register" to register
|----------------------------------|
 '''

verification_fee = 1500

database = {
         "zakka": {
                 "username": "zakka",
                 "password": "something123",
                 "balance": 3000,
                 "is_veried": True
                 }
         }

choice = input("select command: ").lower().strip()
if choice not in ["login", "register", "exit"]:
	print("Invalid command")
elif choice == "register":
         print("fill the form below to register your account")
         username = input("create username: ").lower().strip()
         if username in database:
                 print(f"\nusername {username} already taken")
         else:
                 password = input("\nCreate password")
                 initial_amount = float(input("\ninitial amount: "))
                 database[username] = {
                                 "username": username,
                                 "password": password,
                                 "initial_amount": initial_amount,
                                 "is_verified": False
                         }
         print("\naccount created successfully")
         print(f"\nWelcome {username}")
         print(" ")
         print(database)
         verification = input("Do you want to verify your account?: ").lower().strip()
         if verification == "yes" or "y":
                 if initial_amount > verification_fee:
                         initial_amount -= verification_fee
                         database.update({"is_verified": True})
                         database.update({"initial_amount": initial_amount})
                         print("\nAccount verify successfully")
                 else:
                         print("Insufficient balance")
         elif verification == "no" or "n":
                         print("yuo can choose to verify your account later")
         print(database)
 

