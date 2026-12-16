import getpass
print("PASSWORD STRENGTH CHECKER")
password=getpass.getpass("Enter a sample password")
score=0
if len(password)>=8:
  score+=1
if any(char.isupper() for char in password):
  score+=1
if any(char.islower() for char in password):
  score+=1
if any(char.isdigit() for char in password):
  score+=1
if any(not char.isalnum() for char in password):
  score+=1
if score<=2:
  print("Password strength:weak")
elif score<=4:
  print("Password strength:medium")
else:
  print("Password strength:strong")
        
        
        
