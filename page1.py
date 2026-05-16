print("welcome to the quiz gang")
play = input("do u wanna play?(yes/no) ")

if play.lower() != "yes":
    print("ok bye")
    quit()    
print("lets play :)")
score = 0
a = input("Ordered collection? ")
if a.lower() == "list":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

b = input("Extension of Python file?")
if b.lower() == ".py":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

c = input("Symbol used for comments? ")
if c == "#":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

d = input("Keyword used to define a function? ")
if d.lower() == "def":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

e = input("Loop used for fixed iterations? ")
if e.lower() == "for":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

f = input("Keyword to skip iteration? ")
if f.lower() == "continue":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

g = input("Concept of code reusability? ")
if g.lower() == "Inheritance":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

h = input("Keyword to handle exceptions? ")
if h.lower() == "try":
    print("correct")
    score += 1
else:
    print("incorrect")
    quit()

i = input("Loop used for condition checking? ")
if i.lower() == "while":
    print("correct")
    score += 1 
else:
    print("incorrect")
    quit()

print("You got " + str(score) + "/9 questions correct!")
print("You got " + str((score/9)*100) + "%.")

