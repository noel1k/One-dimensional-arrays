score = [2, 4, 6 ,4]
above = 0
below = 0
average = 0
total = 0

numscore = len(score)
print(numscore)


for i in range(len(score)):
    total = total + score[i]
    print("Score",score[i])
averagescore = total/numscore
print("Average candidate score",averagescore)


for i in range(numscore):
    if (score[i] > averagescore):
        above = above + 1
    elif (score[i] < averagescore):
        below = below + 1
    elif (score[i] == averagescore):
        average = average + 1
        

print("There are" ,below, "many scores below the average")
print("There are" ,above, "many scores above the average")
print("There are" ,average, "many scores equal to the average score")
        
    
