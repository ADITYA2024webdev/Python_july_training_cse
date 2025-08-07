from datetime import date,datetime
a=input("enter the dob to find the age:")
def find_age(dob):
    today = date.today()
    age = today.year - dob.year
    if (today.month, today.day) < (dob.month, dob.day):
        age -=1
    return age
dob = datetime.strptime(a, "%Y-%m-%d").date()
age = find_age(dob)
print( " your age is:",age)

# def find_age(birthdate):
#     today = date.today()
#     age = today.year - birthdate.year - ((today.month, today.day) < (birthdate .month, birthdate.day))
#     return age
#     age=find_age(birthdate)
# print( “your age is:”,age)

