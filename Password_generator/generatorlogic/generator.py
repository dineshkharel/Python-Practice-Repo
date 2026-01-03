import random
from Exceptions import length_excep
def password_generator(length):
    if( length < 8 ):
        raise length_excep.LengthException()
    else:

     digits ='0123456789'
     smallalphabets = 'abcdefghijklmnopqrstuvwxyz'
     capalphabets = smallalphabets.upper()
     # print(capalphabets)
     symbols="!@#$%&*"

     password =[]

     password.append(smallalphabets[random.randint(0,len(smallalphabets)-1)])
     password.append(capalphabets[random.randint(0,len(capalphabets)-1)])
     password.append(digits[random.randint(0,len(digits)-1)])
     password.append(symbols[random.randint(0,len(symbols)-1)])

     all_char = smallalphabets+capalphabets+digits+symbols
     while len(password) != length:
        password.append(all_char[random.randint(0,len(all_char)-1)])
     return ''.join(password)

