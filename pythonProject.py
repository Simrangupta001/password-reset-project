###password generator project 
import random
import string
for k in range(5):
    pass_len =4
    charValue= string.ascii_uppercase + string.ascii_lowercase + string.digits 

    password =""
    for i in range(pass_len):
        password += random.choice(charValue)
    # print( "Automate Generated password suggest to you: ",password)

    pass_len = 2  
    charpun = string.punctuation

    passme ="" 
    for i in range(pass_len):
        passme += random.choice(charpun)

    password +=passme
    print( "Automate Generated password suggest to you: ", password )