question = "What is the Capital of India ?"
answer = input(question + " ")
if answer.lower() == "delhi" :
    print("Correct!")
else :
    print("Wrong!")

score = 0
answer = input("What is 2+2 ?")
if answer == "4" :
    print("Correct!")
    score += 1
else :
    print("Wrong!")
print("Score :",score)

score = 0
answer = input("What is 2 + 2 ?")
if answer == "4" :
    score += 1

answer = input("Capital of India ?")
if answer.lower() == "delhi" :
    score += 1 

answer = input("Python is a programming language ? (Yes/No)")
if answer.lower() == "Yes" :
    score += 1
print("Final Score :",score," /3")
