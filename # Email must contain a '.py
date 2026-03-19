# Email must contain a '.' and '@'
# Email must contain exactly one '@' symbol
# Email must end with '.com', '.org', or '.net'
# Email must not be longer than 254 characters
# Email must start and end with a letter or digit
email = "vish26@live.co.uk"
email = email.strip()
if email == "":
    print("Email cannot be empty.")
elif not('.' in email and '@' in email):
    print("Email must contain a '.' and '@'.")
elif email.count('@') != 1:
    print("Email must contain exactly one '@'")
else:
    print("Email is valid.")