from module import connect

# # 1)

# if __name__ == '__main__':
#     print(__name__)
#     connect()

# 2)

def hello() -> None:
    print('Hello, World !')


def bye() -> None:
    print('Bye, World !')


def main() -> None:
    hello()
    bye()


if __name__ == '__main__':
    main()