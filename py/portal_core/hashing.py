from . import constants
import bcrypt

def password_hashing (password):

    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if len(password) == 0 :
        raise ValueError ("zero length password")    
    if len(password) < 8:
        raise ValueError("password must be at least 8 characters")
    if len(password)>72 :
        raise ValueError ("password length exceeds alloted amount")
    
    salt= bcrypt.gensalt(rounds=constants.cost_factor)
    password_bytes= password.encode('utf-8')

    hashed = bcrypt.hashpw(password_bytes, salt)

    passcode= hashed.decode('utf-8')

    return passcode

def verify_password(user_password, passcode):

    if not isinstance(user_password, str):
        raise TypeError("password must be a string")
    if len(user_password) == 0 :
        raise ValueError ("zero length password")
    if len(user_password) < 8:
        raise ValueError("password must be at least 8 characters")
    if len(user_password)>72 :
        raise ValueError ("password length exceeds alloted amount")

    password_bytes = user_password.encode('utf-8')
    passcode= passcode.encode('utf-8')

    return bcrypt.checkpw(password_bytes, passcode)

def needs_rehash(passcode):

    if not isinstance(passcode, str) or not passcode.startswith("$2b$"):
        raise ValueError("invalid bcrypt hash")

    current_rounds = int(passcode[4:6])

    if constants.cost_factor==current_rounds:
        return False 
    else:
        return True