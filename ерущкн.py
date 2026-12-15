####################################################
# args - arguments
def f (name,age):
    return f"Клиенту {name} исполнилось {age} лет"


data = [67, "ANTON"]

print(f(*data))




# kwargs - keyword argument
data_key = {"name" : "ANTON" , "age": 52}
print(f(**data_key))