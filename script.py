# script.py
import datetime

def greet(name):
    print(f"Hello, {name}!")

def show_time():
    now = datetime.datetime.now()
    print("Current time:", now.strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == "__main__":
    print("Hello, World!")
    print("This is a simple Python script.")
    greet("Chakradhar")
    show_time()