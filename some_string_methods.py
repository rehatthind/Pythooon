s = "hello world!"

print(s.capitalize())
print(s.find("world",0,4))

print(s.lower())
print(s.upper())
print(s.startswith("world",6))

print(s.split(' '))

s_template = "Hello {name}, you are {age} years old."
print(s_template.format(name="Rehat", age=25))