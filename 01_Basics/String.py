
#input Type conversion
name = input("Enter the name:")   
age = int(input("Enter the age:"))    #input Always remain string
marks =float(input("Score is: "))

print("welcome", name)
print("You're ", age)
print("You got", marks)

#Slicing
string="im a studet of cse"
print(string[4:])
print(string[4:9])
print(string[::4])
print(string[4::9])
print(string[-14::-9])

#String Functions
print(string.capitalize())
print(string.replace("a","an"))
print(string.endswith(""))
print(string.find("cse"))
print(string.count("t"))
