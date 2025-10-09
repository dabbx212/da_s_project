# Email must not be empty
# email must cntain a '.' and '@'
# email must contain exactly one '@'
# emial must end with '.com' '.org' or '.net'
# email must not be longer thatn 245 characters
# email must start and end with a letter or digit 
email = input("your email: ")
if email == "":
    print('email must not be empty')
elif not('.' in email and '@' in email):
    print("email must contain . and @")
elif email.count("@") != 1:
    print("eamil must only contain one '@' ")
elif not email.endswith((".com", ".org", ".net")):
    print("email must end with .com, .org , .net .")
elif len(email) > 22:
    print("eamil is too long")
elif (not email[0].isdigit() or not email[0].isalpha()) and (not email[-1].isdigit() or not email[-1].isalpha()):
    print("true")
else:
    print("email is valid")