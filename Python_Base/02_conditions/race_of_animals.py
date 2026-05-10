speed_of_jiraf = input('Enter th speed of jiraf: ')
speed_of_robbit = input('Enter th speed of robbit: ')

v1, v2 = speed_of_jiraf.split(' '), speed_of_robbit.split(' ')
if len(v1) == 1 or len(v2) == 1 :
    print('Enter the particepents meters p/h')
if len(v1) == 2 or len(v2) == 2 :
    v1, v2 = float(v1[0]) / float(v1[1]), float(v2[0]) / float(v2[1])
    if v1 > v2 :
        print('Jiraf is champion !')
    elif v1 < v2 :
        print('Robbit is champion !')
    else :
        print('Friendship has won !')

