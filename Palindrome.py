n=int(input('')) # geting input from user
t=n # store the value of n in t
ans=0 # initialize ans to 0
while n>0: # loop will run until n is greater than 0
    rem=n%10 # get the last digit of n
    ans=ans*10+rem # add the last digit to ans
    n=n//10 # remove the last digit from n
    if t== ans: # check if the original number is equal to the reversed number
        print('palindrome')
    else:
        print('not palindrome')