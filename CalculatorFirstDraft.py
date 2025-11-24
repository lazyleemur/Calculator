#Create a calculator where users can select addition multiplication, or divison
#def selectoptions() :
#    print("Please select a mode: \nA: Addition\nB: Subtraction\nC: Multiplication\nD: Division")
#uinput = input(selectoptions())
uinput = input("Please select a mode: \nA: Addition\nB: Subtraction\nC: Multiplication\nD: Division\n")
try :
    uselection = uinput[0]
except :
    print('Out of range')
firstnum = input('What is the first number of your expression?\n')
secondnum = input('What is the second number of your expression?\n')
try :
    ffn = float(firstnum)
    fsn = float(secondnum)
    if uselection == 'A' :
        answer = ffn + fsn
    elif uselection == 'B' :
        answer = ffn - fsn
    elif uselection == 'C' :
        answer = ffn * fsn
    elif uselection == 'D' :
        answer = ffn / fsn
except :
    print('Invalid input')
print ('The answer is:\t', answer)

