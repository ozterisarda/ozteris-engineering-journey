### Değişkenler
'''
message = "Hello World!"
print(message)
: Hello World!
'''
# Her değişken bir değer tutar. Bu değer güncellenebilir, değer değişkenin üstüne yapıştırılan etikettir.
# Bu kodda message değişkeninin üstüne "Hello World!" etiketini yapıştırırız.
# Sonrasında ise print fonksiyonu ile message değişkeninin etiketini yazdırırız.
'''
message = "Hello World!"
print(message)
message = "What's Up!"
print(message)
: Hello World!
: What's Up!
'''
# Görüldüğü üzere message değişkeninin etiketinin üstüne başka bir etiket yapıştırdık.
# Derleyici kodu baştan sonra sıra sıra okur, dolayısıyla derleyici için message değişkeninin değeri önce "Hello World!" sonra "What's Up!" oldu.

## Değişkenleri Adlandırma
'''
message_1 = "OMG!"
_message2 = "HEY!"
'''
# Değişkenleri adlandırırken sadece sayı, harf ve alt çizgi (_) kullanabiliriz. Boşluk kullanılamaz.
# Ayrıca değişkenler alt çizgiyle başlayabilir, bitebilir. Sayıyla bitebilir ancak başlayamaz.

## Değişkenlerde NameError
'''
message = "Hello world!"
print(mesage)
:Traceback (most recent call last):
:    print(mesage)
:NameError: name 'mesage' is not defined.
'''
# Eğer değişken adımızı yanlış yazarsak yada olmayan bir değişkeni çağırırsak NameError alırız.
# NameError hangi satırda, neyi yanlış yaptığımızı gösterir ve not defined ile tanımlanmadığını söyler.

