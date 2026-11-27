full_name = input("Please enter your full name: ")

#1 find
spacing_index = full_name.find(" ")

#string slicing
first_name = full_name[:spacing_index]
last_name = full_name[spacing_index+1:]

first_name = first_name.capitalize()
last_name = last_name.capitalize()

print("hello", first_name, last_name)