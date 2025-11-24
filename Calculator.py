#2025-09-10 Ha Min Lee (About 4 hours)
#Create a calculator where users can select addition multiplication, or divison

#code to select calculator mode and catching user error (rerun when no input/wrong input)
def getMode() :
    while True :
        userinput = input("Please select a mode: \nA: Addition\nB: Subtraction\nC: Multiplication\nD: Division\n")
        try :
            userselection = userinput[0].upper()
            if userselection == 'A' or userselection == 'B' or userselection == 'C' or userselection == 'D' :
                return userselection
            else :
                print('Invalid selection')
        except :
            print('You have not selected a mode')

mode = getMode()

#code for inputting numbers to be calculated + catching user error (non-digit input)
def getFirstNum() :
    while True :
        firstnum = input('What is the first number of your expression?\n')
        try :
            ffn = float(firstnum)
            return ffn
        except :
            print('Invalid input')
            
firnum = getFirstNum()

def getSecondNum() :
    while True :
        secondnum = input('What is the next number?\n')
        try :
            fsn = float(secondnum)
            return fsn
        except :
            print('Invalid input')
            
secnum = getSecondNum()

def getAnswer() :
    while True :
        if mode == 'A' :
            answer = firnum + secnum
            return answer
        elif mode == 'B' :
            answer = firnum - secnum
            return answer
        elif mode == 'C' :
            answer = firnum * secnum
            return answer
        elif mode == 'D' :
            answer = firnum / secnum
            return answer
        
ans = getAnswer()

print('The answer is:\t', ans)

#try :
#    ffn = float(firstnum)
#    fsn = float(secondnum)
#    if uselection == 'A' :
#        answer = ffn + fsn
#    elif uselection == 'B' :
#        answer = ffn - fsn
#    elif uselection == 'C' :
#        answer = ffn * fsn
#    elif uselection == 'D' :
#        answer = ffn / fsn
#except :
#   print('Invalid input')
#print ('The answer is:\t', answer)

#def selectoptions() :
#    print("Please select a mode: \nA: Addition\nB: Subtraction\nC: Multiplication\nD: Division")
#uinput = input(selectoptions())