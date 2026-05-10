try:
    # body of try. Run if it's clear
    pass
except:
    # body of except. Run there are some errors
    pass
finally:
    # body of finally. Run any way
    pass


n = int(input('Enter number: '))

try:
    print(12 / n)
except ZeroDivisionError as error:
    print('error1')
    raise TypeError('Errorss') from error
# finally:
#     if(n < 0):
#         raise ValueError('You cannot divide nagative numbers')
#     print('Code is completed')