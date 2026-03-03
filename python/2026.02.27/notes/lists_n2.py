## Listelerde Element Değiştirme, Ekleme ve Silme

# Element Değiştirme
'''
numbers = ['0', '1', '2']
print(numbers)
numbers[1] = 3
print(numbers)
: ['0', '1', '2']
: ['0', '3', '2']
'''
# Görüldüğü üzere bir elementi değiştirmek için o elementi liste yardımıyla çağırıyor ve
# değiştirmek isteidğimiz değere eşitliyoruz.

# Element Ekleme
'''
numbers = ['0', '1', '2']
print(numbers)
numbers.append("3")
print(numbers)
: ['0', '1', '2']
: ['0', '1', '2', '3']
'''
# Yine görüldüğü gibi, listeye element eklemenin en basit yolu append() modülünü kullanmaktır.
# Append, listenin sonuna parantez içince yazdığınızı elementi ekleyecektir.
'''
numbers = ['0', '1', '2']
print(numbers)
numbers.insert(1, "3")
print(numbers)
: ['0', '1', '2']
: ['0', '3', '1', '2']
'''
# Bir diğer element ekleme modülü insterttir. Insert ile listenin sipesifik bir indexine
# element ekleyeilirsiniz.

# Element Silme
'''
numbers = ['0', '1', '2']
print(numbers)
del numbers[0]
print(numbers)
: ['0', '1', '2']
: ['1', '2']
'''
# Listeden silinecek elemanın indexini biliyorsanız del kullanabilirsiniz. Yazdığınız indexteki
# eleman listeden silinecektir.
'''
numbers = ['0', '1', '2']
print(numbers)
popped_number = numbers.pop()
print(numbers)
print(popped_number)
: ['0', '1', '2']
: ['0', '1']
: 2
'''
# pop() modülünü kullanarak listenin herhangi yerindeki bir elemanı silebilir ve dilerseniz o elemanı
# yeni bir değişkene atayarak saklayabilirsiniz. Bu sayede silinen eleman kullanıma devam edilebilir.
# Eğer pop()'un parantezi boş bırakılırsa listenin sonundaki eleman poplanır.
'''
numbers = ['0', '1', '2']
print(numbers)
number.remove("0")
print(numbers)
: ['0', '1', '2']
: ['1', '2']
'''
# Eğer silmek istediğiniz elementin indexini bilmiyorsanız yada belli bir elementi direkt değeriyle
# silmek istiyorsanız remowe() modülünü kullanabilirsiniz. Parantez içinde yazdığınız değerdeki
# element silinecektir.
