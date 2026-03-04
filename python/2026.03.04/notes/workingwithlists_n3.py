## Demetler
'''
points = (200, 50)
print(points[0])
print(points[1])
: 200
: 50
'''
# Demetler değiştirilemez listelerdir. Listelerden farklı olarak normal parantezlerle oluşturlur
# ve var oldukları zaman boyunca asla değiştirlemezler. Tuple yani demetlerin içindeki
# elementleri listelerdeki yöntemle çağırabiliriz.
'''
points = (200, 50)
points[0] = 100
: Traceback (most recent call last):
:   File "dimensions.py", line 3, in <module>
:     dimensions[0] = 250
: TypeError: 'tuple' object does not support item assignment
'''
# Görüldüğü gibi eğer bir tuple'ı liste gibi değiştirmeye çalışırsak TypeError alırız.
# Python tuple tipinde bir objenin element değiştirmeyi desteklemediğini söyler.
'''
points = (200, 50, 100, 150)
for point in points:
    print(point)
: 200
: 50
: 100
: 150
'''
# Listelerdeki ile ayı şekilde loop kullanarak listenin elementlerini dolaşabiliriz.
'''
points = (200, 50)
print("Original points: ")
for point in points:
    print(point)
print()
points = (250, 100)
print("Modified points: ")
for point in points:
    print(point)
: Original points:
: 200
: 50
:
: Modified points:
: 250
: 100
'''
# Tuple'lar değiştirilemez ancak üzerlerine yeni değer yazılabilir. Bu bir değerin üstünü çizip
# (silmeden) üstüne başka bişey yazmakla aynı şeydir. İki değer çiftinin yeri değişmez, biri
# diğerinin üstüne yazılır. 
