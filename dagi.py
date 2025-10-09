# must be at least 8 characters
# must include at leaste 1 uppercase
# must include at leaset 1 lowercase
# must not be the same as the email
# must not contain any Space
# must start and end with a letter or digit
# password must not be empty

import re
email = input("Enter your email: ")
password = input("Enter you passwrod: ")
if password == "":
    print("empty password")
elif len(password) <= 8:
    print("too short")
elif re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
    print("✅ Password is valid.")
elif email == password:
    print ("password must not be same as the email")
elif not("" in password):
    print("password must not contain space ")
elif (not password[0].isalnum or not password[-1].isalnum ):
    print ("password must start and end with letter or digit")
else:
    print("password incorrect")
