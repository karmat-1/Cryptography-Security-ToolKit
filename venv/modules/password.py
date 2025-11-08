from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_strenght(password):
    result = zxcvbn(password)
    score = result['score']  # Score is between 0 and 4
    if score == 0:
        response = "very weak password: Score of 0"
    elif score == 1:
        response = "weak password: Score of 1"
    elif score == 2:
        response = "Fair password: Score of 2"
    elif score == 3:
        response = "Strong Password: Score of 3"
    elif score == 4:
        response = "Very strong password: Score of 4"
    else:
        feedback = result.get("feedback")
        warning = result.get("warning")
        suggestions = feedback.get("suggestions")
        response = "weak password: Score of" + str(score) 
        response += "\nwarning: " + warning
        response += "\nsuggestions: "
        for suggestion in suggestions:
            response += " " + suggestion
    return response

def hash_password(password):
    # Generate a salt
    salt = bcrypt.gensalt()
    # Hash the password
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed

def verify_password(password, hashed):
    if bcrypt.checkpw(password.encode(), hashed):
        return "Password is correct! Access granted."
    else:
        return "Password is incorrect! Access denied."

if __name__ == "__main__":
    while True:
        password1 = getpass("Enter a password to check strenght: ")
        print(check_strenght(password1))
        if check_strenght(password1).startswith("weak"):
            print("Please choose a stronger password")
        else:
            break
    hashed_password = hash_password(password1)
    print("Hashed password is:", hashed_password)
    attempt_password = getpass("Re-enter your password for verification: ")
    print(verify_password(attempt_password, hashed_password))
