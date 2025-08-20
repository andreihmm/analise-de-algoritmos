import time

def sum_of_n(n):
    start = time.time()
    the_sum = 0
    for i in range(1,n + 1):
        the_sum = the_sum + i
        end = time.time()
    return (the_sum, end - start)

for j in range(10):
    print('Sum is %d required %.10f seconds' % sum_of_n(100000000))