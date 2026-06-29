from .import constants
import string
import secrets as secret

def generate_password(length):
    if length<12:
        raise ValueError("The length of the password is not secure enough")
    password=[]
    rand= secret.choice(constants.ps_array)    

    for i in range(length):
        if i% rand == 0 and i != 0:
            password.append(secret.choice(constants.sp)) # adding in a mandatory special character
        else:
            password.append(secret.choice(string.ascii_letters + string.digits))

    secret.SystemRandom().shuffle(password) # shuffling this should be rewritten to be more secure than using an existing library
 
    return ''.join(password)


