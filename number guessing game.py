import random #random is a inbuilt module 

num=random.randint(1,5) #random number will be chosen from 1 to 5
print('GUESS GAME')
print('YOU HAVE THREE ATTEMPTS ONLY')

for i in range(3): # value of i is 0,1,2...

    guess=int(input('enter your guess(1-5):'))
    
    if guess==num:
        print('yay..you got this!')
        print('correct guess is',num)
        break
    else :
        print('wrong guess, try again')
    
    if i==2:
        print('you ran out of attempts....')
        print('correct guess was:',num)
        
        