import string
from colorama import Fore, Style, init

init(autoreset=True)

# Load common password dataset
def load_common_passwords(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return set(line.strip() for line in f)
    except FileNotFoundError:
        print(Fore.RED + "[!] Password dataset file not found")
        exit()

# Convert seconds to readable time format
def convert_time(seconds):
    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif minutes < 60:
        return f"{minutes:.2f} minutes"
    elif hours < 24:
        return f"{hours:.2f} hours"
    elif days < 365:
        return f"{days:.2f} days"
    else:
        return f"{years:.2f} years"

# Load dataset
common_passwords = load_common_passwords("xato-net-10-million-passwords-100.txt")

password = input(Fore.CYAN + "Enter your password: ")
print("\n" + Fore.YELLOW + "Password Analysis")
print("-" * 30)

# Check common password list
if password in common_passwords:
    print(Fore.RED + "[!] This password exists in a common password dataset")
    print(Fore.RED + "[!] Estimated time to crack: instantly!!")
    exit()

# Reject short passwords immediately
if len(password) < 8:
    print(Fore.RED + "[!] Password too short - minimum 8 characters required")
    exit()

# Initialise strength score, charset size, and character sets for password analysis
score = 0
charset_size = 0

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

# Length check
score += 1
print(Fore.GREEN + "[+] Good password length")

if any(c.islower() for c in password):
    score += 1
    charset_size += len(lowercase)
    print(Fore.GREEN + "[+] Contains Lowercase Characters")

if any(c.isupper() for c in password):
    score += 1
    charset_size += len(uppercase)
    print(Fore.GREEN + "[+] Contains Uppercase Characters")

if any(c.isdigit() for c in password):
    score += 1
    charset_size += len(digits)
    print(Fore.GREEN + "[+] Contains numbers")

if any(c in symbols for c in password):
    score += 1
    charset_size += len(symbols)
    print(Fore.GREEN + "[+] Contains special characters")

# Prevent charset_size being zero to avoid entropy calculation errors
if charset_size == 0:
    charset_size = 26

# Calculate combinations and crack time
combinations = charset_size ** len(password)
guesses_per_second = 1_000_000_000
seconds = combinations / guesses_per_second

print("\n" + Fore.YELLOW + "Strength Result")
print("-" * 30)

if score <= 1:
    print(Fore.RED + "[-] Weak Password")
elif score == 2:
    print(Fore.YELLOW + "[~] Fair Password")
elif score == 3:
    print(Fore.YELLOW + "[~] Medium Password") 
elif score == 4:
    print(Fore.CYAN + "[+] Strong Password")
else:
    print(Fore.GREEN + "[+] Very Strong Password")

print(Fore.MAGENTA + f"\n Estimated time to crack: {convert_time(seconds)}")