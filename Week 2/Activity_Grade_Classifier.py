user_input = input("Enter student's scores separated by commas(lets say 85,49,49): ")

scores = user_input.split(",")
grades = []

for score in scores:
    score = float(score)

    if score >= 90:
        grade='A'

    elif score >=80:
        grade='B'

    elif score >=70:
        grade='C'

    elif score >=60:
        grade='D'

    else:
        grade='F'

    grades.append(grade)
    print(f"Score: {score:.1f} | Grade: {grade}")