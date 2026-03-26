import os
import time

lives = 10
isover = False
incorsofar = []
todelete = []
hangstage = 0

# teststring = "ijfosjodsjfdsi"
# print(teststring.find("o"))
# this results in 3

#this is prolly so scuffed and the worst way of doing it but hey at least its def not AI
allenglishletters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

#clears the screen
def clearscreen():
    os.system('cls' if os.name == 'nt' else 'clear')


#checks if the word fits the standards
def ogwordcheck():
    global trueword
    global wordrn
    trueword = input("Enter the word to be guessed that's up to 15 letters (not case sensitive) (also don't enter any numbers):\n")
    if len(trueword) > 15:
        print("That's more than 15 letters")
        time.sleep(1.5)
        clearscreen()
        ogwordcheck()
    else:
        pass
    trueword = trueword.lower()
    iswordaletter = all(item in allenglishletters for item in trueword)
    if iswordaletter:
        wordrn = ("_" * len(trueword))
        clearscreen()
    else:
        print("This isn't all letters")
        ogwordcheck()


ogwordcheck()


def wordsofar():
    global isover
    global wordrn

    for pos, char in enumerate(trueword):
        keep = True if char == trueguess else False
        if keep:
            wordrn = (wordrn[:pos] + char + wordrn[(pos + 1):len(trueword)])
        else:
            pass

    notrightsofar = "".join(incorsofar) #sets up what will be printed as not right
    maybeover = wordrn.find("_")
    if maybeover == -1:
        isover = True
    else:
        pass
    #this part defines what will be printed
    clearscreen()
    if isguesscorrect == False:
        print("This word was not in the letter\n")
    else:
        print("This word was in the letter\n")
    print("Letters guessed incorrectly so far: " + notrightsofar + "\n")
    print("You have " + str(lives) + " lives left.\n")
    print("The word so far: " + wordrn)
    
def death():
    clearscreen()
    print("YOU DIED!!!")
    time.sleep(1)
    print("Game by Zander")
    time.sleep(1)
    print("Josh is a bum")
    quit()

def guess():
    global lives
    global trueguess
    global charcheck
    global isguesscorrect
    falses = set(incorsofar)
    
    if lives == 0:
        death()
    else:
        pass
    preguess = input("Guess a letter:\n")
    isguessaletter = all(item in allenglishletters for item in preguess)
    if isguessaletter:
        pass
    else:
        print("ts is not a letter")
        guess()
    trueguess = preguess.lower()
    if len(trueguess) != 1:
        print("That's not 1 letter twin")
        guess()
    charcheck = trueword.find(trueguess)    
    if trueguess in falses:
        print("You have already guessed this")
        time.sleep(1.5)
        clearscreen()
        guess()
    elif charcheck == -1:
        print("This letter is not in the word")
        lives = (lives - 1)
        incorsofar.append(trueguess)
        incorsofar.append(",")
        isguesscorrect = False
    else:
        isguesscorrect = True
    wordsofar()
    if isover == True:
        clearscreen()
        wordsofar()
        print("You've won!\n")
        time.sleep(1)
        print("Game by Zander the goat\n")
        time.sleep(1)
        print("Josh is a bum\n")
        quit()
    else:
        guess()


guess()