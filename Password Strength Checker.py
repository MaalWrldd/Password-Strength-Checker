import re

def check_password_strength(password):
    # Minimum 8 characters
    if len(password) < 8:
        return "Weak: Password too short"
    
    # Must contain at least one uppercase letter
    if not re.search(r"[A-Z]", password):
        return "Weak: Missing uppercase letter"
    
    # Must contain at least one lowercase letter
    if not re.search(r"[a-z]", password):
        return "Weak: Missing lowercase letter"
    
    # Must contain at least one digit
    if not re.search(r"\d", password):
        return "Weak: Missing number"
    
    # Must contain at least one special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "Weak: Missing special character"
    
    return "Strong: Password is secure!"

# Example usage
if __name__ == "__main__":
    user_password = input("Enter your password to check its strength: ")
    result = check_password_strength(user_password)
    print(result)

