#code to add brackets at proper places to maintain bodmas structure
import postfix

#defined elements/tokens
stp = ['%','^','*',"(",')','-','+','/','x']
no = ['1','2','3','4','5','6','7','8','9','0','.']

#it uses recursion to find the innermost bracket () pair and replaces that pair with its answer
def master(exp):
    if not( stp_check(exp) ):
        return exp

    #if it doesn't have any paras, then return the solution
    elif not( para_check(exp) ):
        return str(evaluater(tokenizer(exp)))
    
    else:
        #if it does have paras, isolate the exp inside the para...
        #5*(3+(14/7)) -> 5*(3 + 2) -> 5*5

        fp = bp =fpt= 0
        new_exp = ''
        for i in exp:
            if i == '(':
                #start para sequence
                fp +=1
                fpt+=1
            elif i == ')':
                fp -=1
                bp+=1
            if fpt == bp and fpt>0:
                break
            #and not(fp==1 and bp ==0) :
            elif fp > 0 :
                new_exp+=i
                
        new_exp = new_exp[1:]
        
        res = master(new_exp)
        exp = exp.replace('('+new_exp+(')'),res)
        return master(exp)

def stp_check(exp):
    #checks if the given expression has any operators left in it
    st = False
    for i in range(1,len(exp)):
        #ignores e-05, (scientfic notation)
        if exp[i] in stp and exp[i-1] not in 'Ee':
            st = True
            break
    return st


def para_check(exp):
    #checks if there are any parentheses in the given expression
    st = False
    for i in exp:
        if i =='(':
            st = True
    return st

def tokenizer(exp):
    #tokenizes the given expression into number, operator, number
    count = 0
    operator_index = 0
    for i in exp:
        if count >0 and i in stp:
            #accounts for scientific notation
            if i in '-+' and exp[count-1] in 'eE':
                pass
            else:
                operator_index = count
                break

        count+=1
    
    a = exp[:operator_index]
    o = exp[operator_index:operator_index+1]
    b = exp[operator_index+1:]

    return [a,o,b]
        
def evaluater(exp):
    #returns the evaulated result of the given numbers and operator
    x = float(exp[0])
    y = float(exp[-1])
    op = exp[1]

    if op == '*' or op == 'x':
        return x*y
    elif op == '+':
        return x+y
    elif op == '-':
        return x-y
    elif op =="^":
        return x**y
    elif op == '%':
        return x%y
    else:
        return x/y

def formatter(exp):
    #removes all white spaces and adds a starting and ending bracket if not there
    new_exp = strr = ''
    for i in exp:
        if i != ' ':
            new_exp+=i
    if new_exp[0] !='(' and new_exp[-1] !=')':
        new_exp+=')'
        strr = '('+new_exp
    
        new_exp = strr
    return new_exp

def error(exp):
    # check for backward_para and forward_para equal number
    if exp.count('(') != exp.count(')'):
        return "Mismatched Parentheses"
    #check if all elements are known
    for i in exp:
        if i not in no and i not in stp:
            return "Unknown Symbols"
        


def main():
    print("==================================================================")
    print("Welcome to clx-cli, your personal command line based calculator.")
    print("Type in your expression and I'll solve it up for ya!")
    print("==================================================================")

    exp = input(">>>")
    any_err = None
    any_err = error(formatter(exp))

    if any_err != None:
        print(exp)
        print(any_err)

    else:
        try:
            prob = postfix.bodmas(formatter(exp))
            print(">>>Solution:",master(prob))
        except ZeroDivisionError:
            print(exp)
            print("Cannot divide by zero!")
        except Exception as e:
            print('Error Reason:',e)


    
    

if __name__ == "__main__":
    main()