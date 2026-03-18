# script.py
import datetime

def greet(name):
    print(f"Hello, {name}!")

def show_time():
    now = datetime.datetime.now()
    print("Current time:", now.strftime("%Y-%m-%d %H:%M:%S"))

def show_your_name():
    name = input("Please enter your name: ")
    print(f"Your name is: {name}")
def show_your_date_of_birth():
    dob= input("Please enter your date of birth (YYYY-MM-DD): ")
    try:
        dob_date = datetime.datetime.strptime(dob, "%Y-%m-%d")
        print(f"Your date of birth is: {dob_date.strftime('%Y-%m-%d')}")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
if __name__ == "__main__":
    print("Hello, World!")
    print("This is a simple Python script.")
    greet("Chakradhar")
    show_time()
    show_your_name()
    show_your_date_of_birth()