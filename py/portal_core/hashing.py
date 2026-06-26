import constants
import bcrypt


def password_hashing (password):

    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if len(password) == 0 :
        raise ValueError ("zero length password")
    if len(password)>72 :
        raise ValueError ("password length exceeds alloted amount")
    
    salt= bcrypt.gensalt(rounds=constants.BCRYPT_ROUNDS)
    password_bytes= password.encode('utf-8')

    hashed = bcrypt.hashpw(password_bytes, salt)

    passcode= hashed.decode('utf-8')

    return passcode






    


    