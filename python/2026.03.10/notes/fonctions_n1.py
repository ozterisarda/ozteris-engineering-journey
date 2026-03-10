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

def greet_user(name):
    """Display a simple greeting."""
    print("Hello, "+name.title()+"!")
greet_user("arda")
greet_user("enes")
