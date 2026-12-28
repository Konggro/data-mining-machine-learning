def func(s):
    """too true or false"""
    try:
        float(s)   # handles int, float, negative, '00'
        return True
    except ValueError:
        return False

print(func('26587'))    
print(func('4.2365'))   
print(func('-12547'))   
print(func('00'))       
print(func('A001'))     
print(func('001'))      