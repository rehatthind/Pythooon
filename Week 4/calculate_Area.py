def calculate_area(length,width, height):
    return(length*height*width)
def calculate_perimeter(length,width,height):
    return 4 * (length +width+height)

def print_dimensions(length,width,height):
    print(f"Length: {length}, Width: {width}, Height: {height}")

length = 5
width = 3
height = 2

print(calculate_area(length, width, height))
print(calculate_perimeter(length, width, height))
print_dimensions(length, width, height)
