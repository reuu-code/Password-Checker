
def check_password(password):
    strength = 0
    reasons = []

    # adds strength based on length
    if len(password) >= 12:
        strength += 2
    elif len(password) >= 8:
        strength += 1
    else:
        strength += 0
    print(strength)

    # any() returns true if at least 1 character is lowercase/uppercase/digit
    if any(c.islower() for c in password):
        strength += 1 
        reasons.append("Has lowercase letter")
    if any(c.isupper() for c in password):
        strength += 1  
        reasons.append("Has uppercase letter")    
    if any(c.isdigit() for c in password):
        strength += 1 
        reasons.append("Has number")

    # checks for special characters
    special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"
    if any(c in special_chars for c in password):
        strength += 1
        reasons.append("Has special character")

    # checks for common passwords
    common = ["password", "12345678"]
    if password.lower() in common:
        strength = 0
        reasons.append("Has common password")

    # gives password a rating
    if strength <= 2:
        rating = "Weak"
    elif strength <= 4:
        rating = "Medium"
    else:
        rating = "Strong"
    
    return {"rating": rating, "score": strength, "reasons": reasons}

userpassword = input("Enter password: ")
print(check_password(userpassword))
