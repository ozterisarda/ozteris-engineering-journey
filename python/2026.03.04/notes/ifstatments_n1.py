### If Statments

## Basics
'''
cars = ("bmw", "mercedes", "audi", "ferrari")
for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())
: BMW
: Mercedes
: Audi
: Ferrari
'''
## Operatörler
# If belirtilen şartın sağlanıp sağlanmadığını kontrol eder ve sağlanıp sağlanmamasına bağlı
# yazılan kodları çalıştırır. Üstteki gibi belli bir şartı karşılayan elementlere bir kod dizisi
# sağlamayan elementlere bir kod dizisini uygulayabiliriz.
'''
car = "audi"
print(car == "audi")
print(car == "mercedes")
: True
: False
'''
# If temel olarak belirtilen şartın doğru yada yanlış olduğuna bakar. Python doğruluk ve yanlışlığı
# üstteki gibi ve birkaç farklı yolla inceler. (==) kullanarak "eşit mi?" sorusu sormuş oluruz.
# Python otomatik arkaplanda bu soruya cevap verir. Bu eşitlik çok küçük durumlarla bozulabilir
# O yüzden dikkatli olunmalıdır.
'''
car = "Audi"
print(car.lower() == "audi")
: True
'''
# Eğer büyük küçük harf önemli değilse değeri kontrol etmeden önce yukarıdaki gibi küçültebilir
# ve diğer yollarla standartize edebilirsiniz. Önemli olan yazınızın anlamıysa standartize
# etmek çok faydalıdır. Çünkü diğer türlü Python yazının anlamını önemsemeden yazım hataları
# nedeniyle eleyebilir.
'''
color = "red"
if color != black:
    print("Paint it black!")
: Paint it black!
'''
# Eşitlik kontrolünün tersi de pek tabii vardır. (!=) kullanarak bir durumu "eşit değil mi?"
# sorusuyla sorgulayabiliriz. Cevap eşitse false, eşit değilse true olacaktır. 
'''
age = 41
print(age > 18)
print(age < 18)
print(age <= 18)
print(age >= 18)
: True
: False
: False
: True
'''
# Sayılarda eşitlik kontrolü stringlerle aynı mantıkta gerçekleşir ancak bu sefer eşit,
# eşit değilin yanında büyük, küçük, küçük eşit, büyük eşit de gelir.
'''
age_1 = 18
age_2 = 14
print(age_1 >= 18 and age_2 >= 18)
print(age_1 >= 18 or age_2 >= 18)
: False
: True
'''
# Bazen birden fazla şart koşmak istersiniz. Böyle durumlarda eğer şartların ikisi de sağlanırsa
# true versin istiyorsanız "and", birisi sağlanırsa yeter diyorsanız "or" kullanabilirsiniz.

## In ve Not In
'''
usernames = ["adios","osman123","BABAPRO"]
print("adios" in usernames)
print("cansu41" in usernames)
: True
: False
'''
# Bir elementin bir listede var olduğunu kontrol etmek için "in" kullanılabilir. Bu da 
# operatörlerde olduğu gibi size True yada False sonucu verecektir. 
'''
usernames = ["adios","osman123","BABAPRO"]
print("adios" not in usernames)
print("cansu41" not in usernames)
: False
: True
'''
# Bir öncekinin tersi olarak bir elementin listede olmadığını kontrol etmek istiyorsanız
# "not in" kullanabilirsiniz.

## Introduce If
'''
age = 21
if age >= 18:
    print("You can vote!")
: You can vote!
'''
# En basit If kalıbı tek koşul, tek sonuçtur. 
'''
age = 17
if age >= 18:
    print("You can vote!")
else:
    print("You can't vote!")
: You can't vote!
'''
# Eğer if koşulu sağlanmazsa çalıştırılacak kodlarınız varsa else kullanabilirsiniz.
# Koşul sağlanırsa if, sağlanmazsa else kodları yazdırılır. Else doğası gereği koşulsuzdur
# Else'in koşulu if'in sağlanmamasıdır.
'''
age = 4
if age >= 4:
    print("Your admission cost is $0.")
elif age < 18:
    print("Your admission cost is $5.")
else:
    print("Your admission cost is $8.")
: Your admission cost is $0.
'''
# Gerçek dünyada çoğu sorun çift durumla çözülemeyecek kadar karmaşıktır. İkiden fazla
# durumumuz varsa if-elif-else zinciri kullanabiliriz. Bu yapı istediğimiz kadar durum ek-
# leyebilmemizi sağlar. İstediğiniz kadar elif ekleyebilir ve else kullanmayabilirsiniz.
# if-elif-else zincirinde Python eğer bir durum geçerli olursa geriye kalan durumları atlar.
'''
age = 12
if age >= 4:
    cost = 0
elif age < 18:
    cost = 5
else:
    cost = 8
print("Your admission cost is $"+str(cost)+".")
'''
# Eğer kodumuzu iyileştirmek istiyorsak durumların sonucu olarak bir değişkeni değiştirebilir
# ve sonuç çıktıktan sonra sonucu kullanan tek bir print yazabiliriz. Böylece birden fazla
# kere print yazmamış oluruz. Bu tip kolaylaştırmalar daha büyük koşullandırmalarda çok
# işlevseldir.
'''
requests = ["Oil", "Meat", "Onions"]
if "Oil" in requests:
    print("Buy oil.")
if "Meat" in requests:
    print("Buy meat.")
if "Apple" in requests:
    print("Buy apple.")
'''
# if-elif-else zinciri güçlüdür ancak yanlızca tek bir sonuç üretebilir. Birden fazla sonuç
# üreteceğimizde sıra sıra if'ler kullanırız.
