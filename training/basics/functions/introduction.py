def simple_function(s:str, number_list:list):
    print(f'called simple_function with name={s} and number list={number_list}')
    print('Changing...')
    s = s.lower()
    print(f'lowered name={s}')
    #number_list = [47,11]
    number_list.append(9)
    print(f'after chane: number list={number_list}')
    return 'OK'
    print('unreachable')

def main():
    name = 'HUGO'
    numbers = [1,4,3]
    simple_function(name, numbers.copy())
    print(f'name={name}')
    print(f'number list={numbers}')

if __name__ == '__main__': 
    main()