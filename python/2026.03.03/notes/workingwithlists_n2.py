'''
bands = [Black Sabbath, AC/DC, Nirvana]
for band in bands:
    print("My fav band is, " + band + ".")
    print(band + "is a rock band.")
: My fav band is, Black Sabbath!
: Black Sabbath is a rock band.
: My fav band is, AC/DC!
: AC/DC is a rock band.
: My fav band is, Nirvana!
: Nirvana is a rock band.
'''
# For döngüsünün içinde listemizden seçilip kullanılacak elementi birden fazla kere
# çağırabiliriz. For'un altındaki tüm kodlar listenin tüm elemanları için teker teker
# uygulanır.

## Girinti Sorunlarıyla Mücadele Etmek
'''
bands = [Black Sabbath, AC/DC, Nirvana]
for band in bands:
print("My fav band is, " + band + ".")
: File "magicians.py", line 3 
:     print(magician) 
:         ^ 
: IndentationError: expected an indented block
'''
# Bazen for'un içine yazılmak istenen kodlar for'un dışında kalabilir. Üstteki gibi
# böyle bir durumda IndentationError ile python sizi uyarır ve hatanın yerini gösterir.
# Sizin yapacağınız şey ise kodu doğru yere almaktır.
'''
bands = [Black Sabbath, AC/DC, Nirvana]
for band in bands:
    print("My fav band is, " + band + ".")
print(band + "is a rock band.")
: My fav band is, Black Sabbath.
: My fav band is, AC/DC.
: My fav band is, Nirvana.
: Nirvana is a rock band.
'''
# Üstteki bir durumda ise hata almazsınız çünküü for'un içindeki kodlar işleyerek
# listenizdeki elementler için kodu çalıştırır. Ancak sıra for bitip yalnış girintili
# yazılan koda geldiğinde for band'in aldığı son değer verilir ve yazdırılır.
# Bu bir mantıksal hatadır, syntax ise doğrudur.
'''
message = "Hi!"
    print(message)
: File "hello_world.py", line 2
:     print(message)
:     ^
: IndentationError: unexpected indent
'''
# Eğer lüzumsuz bir girinti yaparsak Python IndentationError verir ve beklenmedik girinti
# yaptığınızı söyler. Girintiler, içine kod yazılacak fonksiyonel kodlar içindir.
'''
bands = [Black Sabbath, AC/DC, Nirvana]
for band in bands:
    print("My fav band is, " + band + ".")
    print("I love them!")
: My fav band is, Black Sabbath.
: I love them!
: My fav band is, AC/DC.
: I love them!
: My fav band is, Nirvana.
: I love them!
'''
# Eğer for'un içinde olmaması gereken bir kodda fazladan bir firinti kullanırsak
# o kod for'un içinde görünebilir ve bir defa yazılması gerekilen kod her defasında
# yazdırılır. 

## Sayısal Listelerle Çalışmak
'''
for value in range(1,5):
    print(value)
: 1
: 2
: 3
: 4
'''
# Pythonda sayısal değerlerle çalışmamızı sağlayan önemli fonksiyonlardan biri range() fonksiyonudur.abs
# Range fonksiyon sayesinde belirttiğimiz aralıktaki tüm sayıları çağırabiliriz.
# Üstteki programda range fonksiyonuyla 1'den 5'e kadar olan sayıları çağırıyoruz ve range bir liste gibi
# çalışıyor. Range'in verdiği değerler teker teker value olarak alınıyor ve print ile basılıyor.
'''
numbers = list(range(1,5))
print(numbers)
: [1, 2, 3, 4]
'''
# Eğer sayılardan bir liste yapmayı otomatikleştirmek istiyorsanız yine range() kullanabilirsiniz.
# Ancak burda kullancağımız bir diğer modül list()'dir. List modülü içinde verdiğimiz geçerli bir
# öğeyi listeye çevirir. Range'in belirttiği 1'den 5'e kadar olan sayıları listeye döker ve numbers
# değişkenine eşitleriz.
'''
even_numbers = list(range(2, 11, 2))
print(even_numbers)
: [2, 4, 6, 8, 10]
'''
# Ayrıca range() fonksiyonunun içine kaçar kaçar gidileceğini belirterek çift, tek, beşerli gibi
# örüntülerde olan sayıları çağırabiliriz.
'''
cubes = []
for value in range(1, 11):
    cube = value**3
    cubes.append(cube)
print(cubes)
: [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
'''
# For ve range fonksiyonlarını aklınıza gelebilecek tüm sayı kombinasyonlarını yaratmak için kullanabilirsiniz.
# Misalen üstteki gibi 1'den 11'e kadar olan tüm sayıların kübünü bulmak için for, range ve
# listeleri kullanıyoruz.
'''
digits = [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
print(min(digits))
print(max(digits))
print(sum(digits))
: 1
: 1000
: 3025
'''
# Bazı Python fonksiyonları istatistik odaklıdır. Mesela üstteki gibi min(), max() ve sum()
# fonksiyonlarının kullanrak bir sayı kümesinin en küçük, en büyük ve toplam değerini bulabiliriz.

## List Comprehensions
'''
cubes = [value**3 for value in range(1,11)]
print(cubes)
: [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
'''
# For ve range kullanarak 1'den 11'e kadar olan sayıları birkaç satır kodla yazdırmıştık.
# List comprehension bu kodu tek satırda yazabilmemizi sağlar. Bu teknik for'u, değişkenleri ve
# içindeki kodu listenin içinde yazarak oluşan çıktıyı direkt olarak liste olarak tanımlar.
# Bu teknik ileri bir konudur ancak çok kullanıldığı için bilmemizde fayda var şimdiden.
 
## Listelerin Parçalarıyla Çalışmak
'''
letters = ["a","b","c","d","e","f"]
print(letters[0:3])
: ['a', 'b', 'c']
'''
# Listelerdeki belli bir grup elementle çalışmak için range() fonksiyonunda yaptığımız gibi
# parantez içine kaçtan kaça istediğimiz yazarız. Yine range()'de olduğu gibi ikinci yazdığımız
# sayı sayılmaz. Böylece a'dan c'ye kadar olan harfleri alırız ve kullanabiliriz.
'''
letters = ["a","b","c","d","e","f"]
print(letters[3:])
: ['e', 'f']
'''
# Eğer iki noktanın sağını boş bırakırsak python soldaki sayıdan listenin sonuna kadar olan
# elementleri seçer. Aynı şey iki noktanın solu için de geçerildir. Eğer sol boş olursa
# listenin başından başlar sağdaki sayıya kadar gider.
'''
letters = ["a","b","c","d","e","f"]
print(letters[-3:])
: ['d', 'e', 'f']
'''
# Eğer sayıları - yaparsak Python sondan başlar. Böylece üstteki gibi sondan üçüncü
# elementten sona kadar yazdırabiliriz.
'''
letters = ["a","b","c","d","e","f"]
print("The first three letters of the alphabet;")
for letter in letters[:3]:
    print(letter.upper())
: The first three letters of the alphabet;
: A
: B
: C
'''
# Listeleri bölmeyi kullanarak listemizin belli bir kısmıyla loop işlemi yapabiliriz. 

## Listeleri Kopyalamak
'''
my_foods = ["Kebab", "Pizza", "Cheeseburger"]
friends_foods = my_foods[:]
print(my_foods)
print(friends_foods)
: ['Kebab', 'Pizza', 'Cheeseburger']
: ['Kebab', 'Pizza', 'Cheeseburger']
'''
# Bir listeyi kopyalamak için listeyi oluşturup kopyalayacağımız listenin baştan
# sona işaretli kısmına eşitlemek yeterli olacaktır. 
# Böylece farklı isimli iki aynı listemiz olacak. Eğer listenin belli bir bölümünü istiyorsak 
# eşitlediğimiz listenin içine "[]" içinde hangi kısmı istediğimizi belirtebiliriz.
'''
my_foods = ["Kebab", "Pizza", "Cheeseburger"]
friends_foods = my_foods[:]
my_foods.append("Cake")
friends_foods.append("Soap")
print(my_foods)
print(friends_foods)
: ['Kebab', 'Pizza', 'Cheeseburger', 'Cake']
: ['Kebab', 'Pizza', 'Cheeseburger', 'Soap']
'''
# Örnekteki gibi listeleri kopyaladıktan sonra ikisine farklı işlemler uygulayıp işleri
# otomatikleştirmiş olabiliriz. Önemli bir not olarak eğer kopya listeyi direkt olarak
# orjinale eşitleseydik bu gerçek bir kopya değil ojinalin yansıması olurdu. Çünkü kopya
# üzerinde orjinalin etiketiyle yaşamaya devam eder ve orjinale yapılan işlemleri kendi de
# uygulardı. Yapmamız gereken baştan sona olan kısmı istediğimizi belirtmek.

