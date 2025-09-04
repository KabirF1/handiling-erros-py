try:
    age = int(input("enter your age:"))
    if(age<18):
        raise ValueError
    else:
      print("your allowed")

except ValueError:
    print("not allowed")