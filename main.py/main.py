rates={"USD":1,"INR":83.2,"EUR":0.92,"GBP":0.79,"JPY":150.0}
def get_number(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Please enter a valid number.")
def calculator():
    a=get_number("First number: ")
    op=input("Operator (+, -, *, /, %, **): ").strip()
    b=get_number("Second number: ")
    if op=="+":
        print("Result:",a+b)
    elif op=="-":
        print("Result:",a-b)
    elif op=="*":
        print("Result:",a*b)
    elif op=="/":
        print("Result:",a/b if b!=0 else "Cannot divide by zero")
    elif op=="%":
        print("Result:",a%b if b!=0 else "Cannot divide by zero")
    elif op=="**":
        print("Result:",a**b)
    else:
        print("Unknown operator.")
def currency():
    print("Available:",", ".join(rates))
    src=input("From currency: ").upper().strip()
    dst=input("To currency: ").upper().strip()
    if src not in rates or dst not in rates:
        print("Currency not supported.")
        return
    amount=get_number("Amount: ")
    result=amount/rates[src]*rates[dst]
    print(f"{amount:.2f} {src} = {result:.2f} {dst}")
def units():
    print("1. Kilometers to Miles\n2. Miles to Kilometers\n3. Kilograms to Pounds\n4. Pounds to Kilograms\n5. Celsius to Fahrenheit\n6. Fahrenheit to Celsius")
    choice=input("Choose: ").strip()
    if choice not in {"1","2","3","4","5","6"}:
        print("Invalid choice.")
        return
    v=get_number("Value: ")
    if choice=="1":
        print(f"{v} km = {v*0.621371:.2f} miles")
    elif choice=="2":
        print(f"{v} miles = {v/0.621371:.2f} km")
    elif choice=="3":
        print(f"{v} kg = {v*2.20462:.2f} lb")
    elif choice=="4":
        print(f"{v} lb = {v/2.20462:.2f} kg")
    elif choice=="5":
        print(f"{v} C = {v*9/5+32:.2f} F")
    else:
        print(f"{v} F = {(v-32)*5/9:.2f} C")
def main():
    while True:
        print("\n--- Calculator & Converter ---")
        print("1. Calculator\n2. Currency Converter\n3. Unit Converter\n4. Exit")
        choice=input("Choose an option: ").strip()
        if choice=="1":
            calculator()
        elif choice=="2":
            currency()
        elif choice=="3":
            units()
        elif choice=="4":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")
main()