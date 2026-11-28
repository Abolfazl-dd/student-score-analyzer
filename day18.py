import pytest
import math


def analyze_scores(scores, pass_mark=50):
    if type(scores) is not list :
        raise ValueError("scores must be a list")
    if len(scores) == 0 :
        raise ValueError("scores must be more than zero")
    if type(pass_mark) not in (int,float) or 100 < pass_mark or pass_mark < 0 or math.isnan(pass_mark):
        raise ValueError("pass mark must be inside range 0-100")
    count = 0
    total_scores = 0
    highest = scores[0]
    lowest = scores[0]
    passed = 0
    for score in scores:
        if type(score) not in(int,float) or math.isnan(score):
            raise ValueError("score must be a number")
        if 100 < score or score < 0 :
            raise ValueError("score must be in range 0-100")
        count += 1
        total_scores += score
        if score < lowest:
            lowest = score
        if score > highest:
            highest = score
        if score >= pass_mark:
            passed += 1
    average = total_scores/count
    return {
        "count": count,
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "passed": passed 
    }






# test section 


#test 1
def test_reject_non_list_input():
    scores = (1,2,3)
    with pytest.raises(ValueError):
        analyze_scores(scores)

#test 2 
def test_reject_empty_list():
    scores = []
    with pytest.raises(ValueError):
        analyze_scores(scores)

#test 3
def test_reject_bool_and_non_numerical():
    scores = [60,"test"]
    with pytest.raises(ValueError):
        analyze_scores(scores)

#test 4
def test_reject_outside_range():
    scores = [105,200]
    with pytest.raises(ValueError):
        analyze_scores(scores)


#test 5 
def test_reject_nan_score():
    scores = [60, float("nan"), 80]
    with pytest.raises(ValueError):
        analyze_scores(scores)



#test 6
def test_reject_outside_range_pass_mark():
    scores = [56,70]
    with pytest.raises(ValueError):
        analyze_scores(scores,110)


#test 7
def test_reject_bool_pass_mark():
    scores = [56,70]
    with pytest.raises(ValueError):
        analyze_scores(scores,True)


#test 8
def test_return_specified_dictionary():
    scores = [40, 60, 80, 90]
    assert analyze_scores(scores) == {
    "count": 4,
    "average": 67.5,
    "highest": 90,
    "lowest": 40,
    "passed": 3
}


#test 9
def test_reject_inf_score():
    scores = [60, float("inf"), 80]
    with pytest.raises(ValueError):
        analyze_scores(scores)


#test 10
def test_reject_nan_pass_mark():
    scores = [60, 70, 80]
    with pytest.raises(ValueError):
        analyze_scores(scores,float("nan"))



#test 11 
def test_reject_non_numerical_pass_mark():
    scores = [60,70]
    with pytest.raises(ValueError):
        analyze_scores(scores,"50")



#test 12 
def test_reject_bool_score():
    scores = [60,True]
    with pytest.raises(ValueError):
        analyze_scores(scores)



#test 13
def test_reject_inf_pass_mark():
    scores = [60, 70, 80]
    with pytest.raises(ValueError):
        analyze_scores(scores,float("inf"))