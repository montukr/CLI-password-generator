import random
import string
import datetime
import os

def get_user_preferences():
    print("=== Password Generator ===")
    print()
    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))
            if length < 4:
                print("Password length must be at least 4 characters!")
                continue
            break
        except ValueError:
            print("Please enter a valid number!")

    charset = ""

    if input("Include lowercase letters? (y/n): ").lower().startswith('y'):
        charset += string.ascii_lowercase

    if input("Include uppercase letters? (y/n): ").lower().startswith('y'):
        charset += string.ascii_uppercase

    if input("Include digits? (y/n): ").lower().startswith('y'):
        charset += string.digits

    if input("Include special characters? (y/n): ").lower().startswith('y'):
        charset += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    if not charset:
        print("Warning: No character types selected! Using lowercase letters by default.")
        charset = string.ascii_lowercase

    while True:
        try:
            num_passwords = int(input("How many passwords to generate? "))
            if num_passwords < 1:
                print("Must generate at least 1 password!")
                continue
            break
        except ValueError:
            print("Please enter a valid number!")

    return length, charset, num_passwords

def generate_password(length, charset):
    password = ''.join(random.choice(charset) for _ in range(length))
    return password

def evaluate_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)

    char_types = sum([has_lower, has_upper, has_digit, has_special])
    score += char_types
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    elif score <= 6:
        return "Strong"
    else:
        return "Very Strong"

def save_to_file(passwords):
    filename = "generated_passwords.txt"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(f"\n=== Password Generation Session ===\n")
            file.write(f"Generated on: {timestamp}\n")
            file.write("-" * 40 + "\n")

            for i, pwd_info in enumerate(passwords, 1):
                file.write(f"{i}: {pwd_info['password']}\n")
                file.write(f"   Length: {len(pwd_info['password'])}\n")
                file.write(f"   Strength: {pwd_info['strength']}\n")
                file.write("\n")

            file.write("=" * 40 + "\n")

        print(f"✓ Passwords saved to {filename}")

    except Exception as e:
        print(f"Error saving to file: {e}")


def display_passwords(passwords):

    print("\nGENERATED PASSWORDS:\n")

    for i, pwd_info in enumerate(passwords, 1):
        password = pwd_info['password']
        strength = pwd_info['strength']
        if strength == "Weak":
            strength_display = f"🔴 {strength}"
        elif strength == "Medium":
            strength_display = f"🟡 {strength}"
        elif strength == "Strong":
            strength_display = f"🟢 {strength}"
        else:
            strength_display = f"🟢 {strength}"

        print(f"{i:2d}: {password}")
        print(f"    Length: {len(password)} | Strength: {strength_display}")
        print()

def main():
    try:
        length, charset, num_passwords = get_user_preferences()

        passwords = []
        print(f"\nGenerating {num_passwords} password(s)...")

        for _ in range(num_passwords):
            password = generate_password(length, charset)
            strength = evaluate_strength(password)
            passwords.append({
                'password': password,
                'strength': strength
            })

        display_passwords(passwords)

        if input("Do you want to save these passwords to a file? (y/n): ").lower().startswith('y'):
            save_to_file(passwords)


        print("\nThank you for using Password Generator! 🔐")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user. Goodbye!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
