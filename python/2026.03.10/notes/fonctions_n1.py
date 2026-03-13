### Fonksiyonlar
## Bir Fonksiyon Tanımlamak
'''
def greet_user():
    """Display a simple greeding."""
    print("Hello, User!")

greet_user()
: Hello, User!
'''
# Fonksiyonlar pythonda bir kod yapısını bir defa tanımlayıp daha sonra fonksiyonu çağırarak
# o uzun kodu çalıştırabilmemizi sağlayan yapılardır. Bir fonksiyon oluşturmak için 
# def fonksiyon_ismi:
#     kodlar
# yapısını kullanabiliriz. Daha sonrasında ise fonksiyon_ismi() yapısıyla fonksiyonu çağırabilir
# ve başta içine yazdığımız kodların çalışmasını sağlayabiliriz. İstediğimiz yerde, istediğimiz
# zamanda, uğraşmadan. Ayrıca ek bir bilgi olarak fonksiyonun yanındaki açtığımız paranteze
# fonksiyonun kodunu çalıştırması için ihtiyacı olan bilgileri girebiliriz. Yukarıdaki
# örneğimizde parantezler boştur çünkü fonksiyon kodun çalışması için bir bilgiye ihtiyaç
# duymaz. Kodun içinde gördüğümüz ve """ """ içindeki açıklama ise fonkisyonun ne işe yaradığını
# açıklamaya yarar. Kodun okunmasında büyük bir kolaylık sağlar.
'''
def greet_user(name):
    """Display a simple greeting."""
    print("Hello, "+name.title()+"!")
greet_user("arda")
greet_user("enes")
: Hello, Arda!
: Hello, Enes!
'''
# Fonksiyonun parantezine bilgi ekleyerek fonksiyonu farklı durumlar için özel çalıştırabi-
# lirsiniz. Bunu yapmak için fonksiyonu oluştururken paranteze bir değişken girin ve fonksiyonun
# içinde değişkeni doğru yere koyun. Böylece değişken farklı değerler aldığında kodu ona göre
# farklı çalıştıracaktır. Ayrıca ek bir bilgi olarak fonksiyonu oluştururken istediğimiz
# name değişkenine parametre, fonksiyonu çalıştırırken yazdığımız "arda" veya "enes" isimleri
# ise argument olarak adlandırılır. Bir argumanı fonksiyonun içine yazıp çalıştırdığımızda
# arguman fonksiyona iletilir ve değeri parametrede saklanır.   

