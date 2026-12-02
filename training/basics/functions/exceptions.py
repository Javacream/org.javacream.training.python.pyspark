def is_valid(s:str):
    if len(s) >= 3:
        return True
    else:
        return False

def count_characters(s:str, char):
    if type(s) == str:
        return s.count(char)
    else:
        raise Exception('name hat den falschen Typ')
def main():
    name = 42
    substring = 'u'
    try:
        number_of_characters = count_characters(name, substring)
        print(number_of_characters)
    except Exception as e:
        print(e)

if __name__ == '__main__':
    main()