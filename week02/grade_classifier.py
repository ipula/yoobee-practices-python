# exercise 02 grade classifier

# get user scores via input
user_scores = input("Enter your scores in following format [score1,score2,score3,....] : \n")

# convert scores input to list
list_of_scores = user_scores.split(",")

# create a loop for show scores and grades

scores_and_grades = ""

for user_score in list_of_scores:
    score = float(user_score)
    if score >= 90 and score <= 100:
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and Grade is : A\n"
    
    elif score < 90 and score >= 80 :
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and Grade is : B\n"
    
    elif score < 80 and score >= 70 :
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and Grade is : C\n"
    
    elif score < 70 and score >= 60 :
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and Grade is : D\n"
    
    elif score < 60 :
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and Grade is : F\n"
    
    else :
        scores_and_grades = scores_and_grades + f" Score is : {score:.2f} and it is invalid .\n"
         
# print out the scores and grades
print(scores_and_grades)
