import math
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    s=0
    for i in range(len(class_scores)):
        s+=pow(sum(class_scores)/len(class_scores)-class_scores[i],2)
    sd=pow(s/len(class_scores),0.5)
    return (score-sum(class_scores)/len(class_scores))/sd