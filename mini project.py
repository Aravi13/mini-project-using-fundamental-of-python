# menu_project.py

def even_odd():
    n = int(input("Enter number: "))
    print("Even" if n % 2 == 0 else "Odd")


def grade_system():
    marks = int(input("Enter marks: "))
    if marks >= 90:
        print("A")
    elif marks >= 75:
        print("B")
    elif marks >= 60:
        print("C")
    elif marks >= 50:
        print("D")
    else:
        print("F")


def number_type():
    n = int(input("Enter number: "))
    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")


def leap_year():
    year = int(input("Enter year: "))
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print("Leap Year")
    else:
        print("Not Leap Year")


def smallest_of_three():
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = int(input("Enter c: "))
    print("Smallest:", min(a, b, c))


def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operator (+,-,*,/): ")

    if op == '+':
        print(a + b)
    elif op == '-':
        print(a - b)
    elif op == '*':
        print(a * b)
    elif op == '/':
        print(a / b if b != 0 else "Division by zero error")
    else:
        print("Invalid operator")


def voting():
    age = int(input("Enter age: "))
    print("Eligible" if age >= 18 else "Not Eligible")


def char_type():
    ch = input("Enter character: ")
    if ch.isalpha():
        print("Vowel" if ch.lower() in 'aeiou' else "Consonant")
    else:
        print("Other")


def list_operations():
    l = [1, 22, 3, 44, 55, 6, 11, 1200]
    print("Original list:", l)

    l.insert(6, 4)
    l.remove(44)
    l.append(88)
    l.pop(2)
    l.extend([1, 2, 3, 546])

    print("Updated list:", l)


def string_operations():
    s = "HelloWorld"
    print("Original:", s)

    s = s[:6] + "Python" + s[6:]
    s = s.replace("World", "")
    s = s + "2024"
    s = s[:2] + s[3:]
    s = s + "Programming"

    print("Updated:", s)


def login_system():
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "1234":
        print("Login Successful")
    else:
        print("Invalid Login")


def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Even or Odd")
        print("2. Grade System")
        print("3. Number Type")
        print("4. Leap Year")
        print("5. Smallest of Three")
        print("6. Calculator")
        print("7. Voting Eligibility")
        print("8. Character Type")
        print("9. List Operations")
        print("10. String Operations")
        print("11. Login System")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            even_odd()
        elif choice == '2':
            grade_system()
        elif choice == '3':
            number_type()
        elif choice == '4':
            leap_year()
        elif choice == '5':
            smallest_of_three()
        elif choice == '6':
            calculator()
        elif choice == '7':
            voting()
        elif choice == '8':
            char_type()
        elif choice == '9':
            list_operations()
        elif choice == '10':
            string_operations()
        elif choice == '11':
            login_system()
        elif choice == '0':
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    menu()