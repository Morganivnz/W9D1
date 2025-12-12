from rules import simple_rule

def main():
    print("=== Diabetes CLI Check-In ===")
    user_input = input("Enter your blood sugar number (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("Peace. Stay safe and stay on top of your numbers.")
        return

    try:
        value = float(user_input)
        result = simple_rule(value)
        print(f"Result: {result}")
    except ValueError:
        print("That wasn’t a valid number. Safe default: please recheck and talk to your care team if needed.")

if __name__ == "__main__":
    main()
print("CLI is running on the new branch.")
