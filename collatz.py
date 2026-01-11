# With number n, find the number of steps it takes to reach 1
# If n is even, divide by 2
# If n is odd, multiply by 3 then add 1

def collatz(n):
    
    origin_num = n
    
    steps = 0
    
    if n <= 1:

        print('Try Again')
        
    while n != 1:
        
        if n % 2 == 0:
            n = n / 2
            
            steps += 1
            
        else:
            n = n * 3 + 1
            
            steps += 1

    print(f'It took {steps} steps to reach 1 from {origin_num}')

usr_inpt = input('Enter integer: ')

num = int(usr_inpt)

if num > 0:
    
    collatz(num)
    
else:
    
    print('That is not a valid integer.')
