import random
import string
def generate_password(length, use_upper, use_digits, use_symbols):
    characters = string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    if not characters:
        characters = string.ascii_lowercase
    password = []
    # Make sure at least one character from each selected type is included
    if use_upper:
        password.append(random.choice(string.ascii_uppercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))
    # Fill the rest of the password
    for _ in range(length - len(password)):
        password.append(random.choice(characters))
    # Shuffle so the guaranteed characters aren't always at the start
    random.shuffle(password)
    return ''.join(password)
def main():
    print("=" * 40)
    print("       PASSWORD GENERATOR TOOL")
    print("=" * 40)
    while True:
        try:
            length = int(input("\nEnter desired password length (min 4): "))
            if length < 4:
                print("Length must be at least 4. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    print("\nChoose complexity options (y/n):")
    use_upper = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
    use_digits = input("Include digits (0-9)? (y/n): ").strip().lower() == 'y'
    use_symbols = input("Include symbols (!@#$...)? (y/n): ").strip().lower() == 'y'
    print("\nHow many passwords do you want to generate?")
    try:
        count = int(input("Enter count (default 1): ").strip() or "1")
    except ValueError:
        count = 1
    print("\n" + "=" * 40)
    print("       GENERATED PASSWORD(S)")
    print("=" * 40)
    for i in range(count):
        pwd = generate_password(length, use_upper, use_digits, use_symbols)
        print(f"Password {i+1}: {pwd}")
    print("=" * 40)
    again = input("\nGenerate more passwords? (y/n): ").strip().lower()
    if again == 'y':
        main()
    else:
        print("\nThank you for using Password Generator. Stay secure!")
if __name__ == "__main__":
    main()
