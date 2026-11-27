def calculation(student_marks):
    return sum(student_marks)

def average_marks(total):
    return total / 5

def check_results(student_marks):
    if all(mark >= 35 for mark in student_marks):
        return "Pass"
    else:
        return "Fail"

def check_eligibility(student_marks):
    if all(mark >= 35 for mark in student_marks) and average_marks(sum(student_marks)) >= 50:
        return "Eligible"
    else:
        return "Not Eligible"

if __name__ == "__main__":
        name=input("Enter the name of the student: ")
        student_marks = []
        for i in range(5):
            mark = float(input(f"Enter the mark for subject {i+1}: "))
            student_marks.append(mark)

        total = calculation(student_marks)
        average = average_marks(total)
        result = check_results(student_marks)
        eligibility = check_eligibility(student_marks)
        print("student name:", name)
        print("Total Marks:", total)
        print("Average Marks:", average)
        print("Result:", result)
        print("Eligibility:", eligibility)
