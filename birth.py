import json
import os
class BudgetManager:
        def __init__(self, filename="BadgetManager.json"):# methodes class
            self.filename = filename
            self.__balance = 0.0
            self.__history = [ ]
            if os.path.exists(self.filename):
                print("checking file...")
                self.read_data()
            else:
                print("making a new file...")
        def read_data(self):
             try:
                 with open(self.filename, "r") as f:
                        read_file = json.load(f)
                        self.__balance = read_file.get("balance", 0.0)
                        self.__history = read_file.get("history", [ ])
             except Exception as e:
                 print(f"E error: {e}")
        def view_history_balance(self):#view history and account balance
                        print(f"account balance: {self.__balance}")
                        for i in self.__history:
                            print(f"history: {i}")
                        print("done")                
        def earn(self):#Deposit
                try: 
                    earn_user = float(input("Enter the deposit amount: "))#user account balance
                    print("Account balance increased.")
                    self.__balance += earn_user
                    self.save_data()
                except ValueError:
                    print("Pleas Enter a Number!!")  
                except Exception as e:
                    print(f"Error1: {e}")
                    return
        def expense(self):#Purchase
                try: 
                    spending_on = input("What do you want to buy: ")# somthing the user has spent mony on
                except ValueError:
                    print("Pleas do not enter number!")
                    return
                try:
                    price_thing = float(input("Enter the price of the item: "))
                    if price_thing > self.__balance: 
                        print("low mony")
                        return
                    print("purchace recorded.")
                    self.__history.append({"item": spending_on, "spent": price_thing})
                    self.__balance -= price_thing
                    self.save_data()
                    print(f"account balance: {self.__balance}")
                except ValueError:
                   print("Please enter a number! ")
                   return            
        def save_data(self):
             try:
                    data_to_save = {
                                    "balance": self.__balance,
                                    "history": self.__history
                        }
                    with open(self.filename, "w") as f:
                        json.dump(data_to_save, f)  
             except Exception as e:
                    print(f"Error2: {e}")   
        def clear_history(self):
            user_caution = input("Are you sure you want to clear the history? yes_or_no: ").lower()
            if user_caution == "yes": 
                 self.__history.clear()                  
                 self.save_data()  
                 print("History successfully deleted□")
            elif user_caution == "no":
                self.save_data()
                print("History was not delet■")
            else: print("Spelling error~")         
user_wallet = BudgetManager()
# ____________User selection menu______________
def menu():
    while True:
        try:
            print("__1.New purchase")
            print("__2.View history")
            print("__3.Deposit")
            print("__4.Delet history")
            print("__5.Exit")
            choice = input("__________Select on of options: ")
            if choice == '5':
                print("exit")
                break
            elif choice == '1':
                user_wallet.expense()
            elif choice == '2':
                user_wallet.view_history_balance()
            elif choice == '3':
                user_wallet.earn()
            elif choice == '4':
                user_wallet.clear_history()
            else:
                print("     ____________Please select one of the options____________")
        except Exception as e:
             print(f"Error4: {e}")           
menu()






            