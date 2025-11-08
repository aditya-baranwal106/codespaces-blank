import pandas as pd
import os

car_data = {
    "RegNo": ["L001", "F002", "M003", "B004", "A005", "MS006", "AM007", "LX008", "TY009", "NS010"],
    "Brand": ["Lamborghini", "Ferrari", "Mercedes", "BMW", "Audi", "Maserati", "Aston Martin", "Lexus", "Toyota", "Nissan"],
    "Model": ["Aventador", "Roma", "AMG GT", "M5", "R8", "Levante", "DB11", "LC 500h", "Supra", "GT-R"],
    "Price": [120000, 115000, 95000, 85000, 90000, 98000, 130000, 95000, 70000, 85000],
    "Country": ["Italy", "Italy", "Germany", "Germany", "Germany", "Italy", "UK", "Japan", "Japan", "Japan"],
    "Branch": ["Delhi", "Mumbai", "Bangalore", "Pune", "Hyderabad", "Delhi", "Mumbai", "Chennai", "Delhi", "Bangalore"]
}

def create_csv():
    if not os.path.exists("luxurycars.csv"):
        df = pd.DataFrame(car_data)
        df.to_csv("luxurycars.csv", index=False)
        print("'luxurycars.csv' created with default data.")

def read_data():
    return pd.read_csv("luxurycars.csv")

def show_all():
    df = read_data()
    print("\nAll Luxury Cars:")
    print(df.to_string(index=False))

def add_car():
    df = read_data()
    print("\nEnter new car details:")
    reg = input("Registration No: ").upper()
    brand = input("Brand: ").capitalize()
    model = input("Model: ").title()
    price = float(input("Price (INR/day): "))
    country = input("Country of Origin: ").capitalize()
    branch = input("Branch: ").capitalize()

    new_row = {"RegNo": reg, "Brand": brand, "Model": model, "Price": price,
               "Country": country, "Branch": branch}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv("luxurycars.csv", index=False)
    print("Car added successfully!")

def search_by_brand():
    df = read_data()
    brand = input("\nEnter brand name to search: ").capitalize()
    result = df[df["Brand"] == brand]
    if result.empty:
        print("No cars found for this brand.")
    else:
        print("\nSearch Results:")
        print(result.to_string(index=False))

def show_by_branch():
    df = read_data()
    branch = input("\nEnter branch name: ").capitalize()
    result = df[df["Branch"] == branch]
    if result.empty:
        print(f"No cars found at {branch} branch.")
    else:
        print(f"\nCars available at {branch} branch:")
        print(result.to_string(index=False))

def main_menu():
    create_csv()
    while True:
        print("\nLuxury Car Table Management System")
        print("1. Show all cars")
        print("2. Add new car")
        print("3. Search cars by brand")
        print("4. Show cars by branch")
        print("5. Exit")

        choice = input("Enter your choice (1–5): ")

        if choice == '1':
            show_all()
        elif choice == '2':
            add_car()
        elif choice == '3':
            search_by_brand()
        elif choice == '4':
            show_by_branch()
        elif choice == '5':
            print("Thank you for using the system! Goodbye.")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

main_menu()