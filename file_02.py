name = "Ivan"
name ="Alex"
a = "Hello {}"
result =a.format(name)
print(result)

first_name = "Zhanna"
last_name = "Loban"
a = '{} {}'
result = a.format(first_name, last_name)
print ("Мою маму зовут " +  result)

result2 = f'{first_name} {last_name}' # заменяет две строки выше
print ("Мою маму зовут " +  result2)
