def check_name(name):
    if name == "":
        raise ValueError('name is empty')
    return name
print(check_name('Ravi'))

try :
    print(check_name(''))
except ValueError as e:
    print("Error:",e)
print("done")