## Listelerle Çalışırken Index Hatalarını Çözmek
'''
numbers = ["1", "2", "3"]
print(numbers[3])
: Traceback (most recent call last):
:  File "motorcycles.py", line 3, in <module>
:    print(motorcycles[3])
:IndexError: list index out of range
'''
# Eğer 3 elementli bir listede index 3'ü yani olmayan bir indexi çağırırsak out of range
# hatası alırız.
'''
numbers = []
print(numbers[-1])
: Traceback (most recent call last):
:  File "motorcycles.py", line 3, in <module>
:    print(motorcycles[3])
:IndexError: list index out of range
'''
# Liste boş ise bir indexe erişmeye çalıştığımızda yine out of range hatası alırız. 

