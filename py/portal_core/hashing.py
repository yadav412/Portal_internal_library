import constants
import bcrypt


def password_hashing (password):

    passwordcheck= str(password)

    if len(passwordcheck) == 0 :
        raise ValueError ("zero length password")
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if len(password)>72 :
        raise ValueError ("password length exceeds alloted amount")
    
    salt= bcrypt.gensalt(rounds=constants.BCRYPT_ROUNDS)



    


    