while True:
    first = float(input("vvedite pervoe chislo: "))
    o = input("vvedite operator (-, +, *, /) : ")
    second = float(input("vvedite vtoroe chislo: "))

    res = 0

    if o == "+":
        res = first + second
    
    print("vash rezultat: ", res)

    repeat = input("povorit eshye raz y/n ?")

    if repeat == 'n':
        break