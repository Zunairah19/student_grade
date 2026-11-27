from student_marks import calculation, average_marks, check_results


def test_calculation():
    assert calculation([80, 90, 70, 85, 95 ]) == 420

def test_average_marks():
    assert average_marks(420) == 84

def test_check_results(): 
    assert check_results([80, 90, 70, 85, 95]) == "Pass"

    assert check_results([30, 40, 50, 60, 70]) == "Fail"