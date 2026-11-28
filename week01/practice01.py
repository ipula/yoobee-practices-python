projectName = input("Enter project name : ")
bugId = input("Enter bug id: ")
bugDescription = input("Enter bug description : ")
bugSeverityScore = int(input("Enter bug severity score (1-5) : ")) # only 1-5 is allowed
estimateTime = float(input("Enter estimate hours to fix the bug : "))
developerHourlyRate = float(input("Enter developer hourly rate : "))
isReproduciable = input("Is bug reproducible (y/n) : ") #only use y and n values
testingTime = estimateTime *(25/100)

#estimated fixing cost without testing

fixingCost = estimateTime * developerHourlyRate
print(f"total fixing cost without testing is : ${fixingCost:.2f}")
print(f"Total testing time : {testingTime:.2f}")

# calculate total cost with testing
totalTime = estimateTime + testingTime
totalCost = fixingCost + (developerHourlyRate * testingTime)
print(f"total fixing cost with testing is : ${totalCost:.2f}")
print(f"total fixing time with testing is : {totalTime:.2f}")

#check bug is critical or not
if bugSeverityScore >= 4:
    print(f"The bug which has ID of {bugId} is critical")
else :
    print(f"The bug which has ID of {bugId} is not critical")

# check bug fixing requires 8 hours or more

if totalTime > 8 :
    print(f"The bug which has ID of {bugId} is need {totalTime:.2f} hours to fix")
else :
    print(f"The bug which has ID of {bugId} is need less than 8 hours to fix")

# check bug fixing exceed $1000 

if totalCost > 1000:
    print(f"The bug which has ID of {bugId} is cost ${totalCost:.2f}")
else :
    print(f"The bug which has ID of {bugId} is cost less than $1000 to fix, which is ${totalCost:.2f}")

#check bug is critical and reproducible
if bugSeverityScore >= 4 and isReproduciable == 'y':
    print(f"The bug which has ID of {bugId} is critical and reproducible")
elif  bugSeverityScore >= 4 and isReproduciable == 'n':
    print(f"The bug which has ID of {bugId} is critical and cannot reproducible")
elif  bugSeverityScore < 4 and isReproduciable == 'y':
    print(f"The bug which has ID of {bugId} is not critical and reproducible")
else :
    print(f"The bug which has ID of {bugId} is not critical and cannot reproducible")

