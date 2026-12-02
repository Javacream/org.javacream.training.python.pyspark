def my_func():
    print('called my_func')


def main():
    my_func()

if __name__ == '__main__':
    main()

def my_func():
    print('CHANGED: called my_func')

def print(*foo):
    pass

main()
