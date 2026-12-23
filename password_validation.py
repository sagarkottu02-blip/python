password=input("enter password: ")
if len(password)<8:
    print("password must contain at least 8 characters")
elif not any(ch.isupper() for ch in password):
    print("include an uppercase letter")
elif not any(ch.islower() for ch in password):
    print("include  Lowercase letter")
elif not any(ch.isdigit() for ch in password):
    print("include digit")
elif not any(ch.isalnum() for ch in password):
    print("include a special character")
else:
    print("valid password")