### Dizeler
'''
"This is a string."
'This is also a string'
'''
# Dizeler pythonda tırnaklar içine yazılan her şeydir. Ayrıca pythondaki bir veri tipi olarak sınıflandırılabilir.
# Dizeleri çift tırnak yada tek tırnakla gösterebiliriz.
'''
'In python "Strings" is important'
"The language of 'Python'"
'''
# Ayrıca iki farklı yöntemi birbiri içinde kullanarak esneklik kazanmış oluruz.

## Metodlarla Dizeleri Değiştirme
'''
name = "ada lovelace"
print(name.title())
: Ada Lovelace
'''
# Pythonda değişkenlere değişken.metod() kalıbıyla etki edebiliriz.
# Göründüğü üzere .title() metodu name değişkenine etki ederek değişkenin içindeki yapıları başlığa dönüştürdü yani baş harflerini büyüttü.
# Her metodu bir parantez () eşlik eder çünkü metodlar işlerini yapmak için genellikle parantez içinde bilgiye ihtiyaç duyar.
# Ancak title() metodu parantez içinde iblgiye ihtiyaç duymaz.
'''
name = "Ada Lovelace"
print(name.upper())
print(name.lower())
: ADA LOVELACE
: ada lovelace
'''
# Metodlar çeşitlidir. Yukarıdaki gibi upper() ve lower() kullanarak tamamen büyük harf yada tamamen küçük harf yazdırabiliriz.
# lower() metodu çoğu zaman veri saklamada ihtiyaç duyulur. Çünkü çoğu zaman kullanıcıdan alınan veri güvenilir olmaz.
# Metod kullanarak kullanıcıdan alınan güvenilir olmayan veriyi belli bir standarda oturtabiliriz.
'''
first_name = "Arda"
last_name = "Özteriş"
full_name = first_name + " " + last_name
print(full_name)
: Arda Özteriş
'''
# Kimi zaman dizeleri birleştirmek de kullanışlıdır.
# Misalen üstteki örnekteki gibi ilk adı ve soyadı ayrı ayrı tanımlamak ancak tüm ad olarak değişkene atamak isteyebilirsiniz.
# Bunun için "+" kullanırız ve dizelerde "+" birleştirmeye yarar.
'''
first_name = "Arda"
last_name = "Özteriş"
full_name = first_name + " " + last_name
print("Hello, " + full_name.title() + "!")
: Hello, Arda Özteriş!
'''
# Değişkenlerde sakladığınız bilgileri kullanarak hazır mesajlar hazırlamak için yukarıdaki gibi bir print kullanabilirsiniz.
# Bu şekilde her seferinde Hello, ve ! yazmak zorunda kalmayız.
'''
first_name = "Arda"
last_name = "Özteriş"
full_name = first_name + " " + last_name
message = "Hello, " + full_name.title() + "!"
print(message)
: Hello, Arda Özteriş!
'''
# Yukarıdaki gibi hazır mesaj kalıbını bir değişkene atayarak işimizi daha da kolaylaştırabiliriz.
# Pythonda her seferinde elle string yazmak yerine değişkenlere atayarak otomasyon sağlamak avantajlıdır.

## \ ile Dizelerin Arasına Görünmeyen Komut Ekleme
'''
print("Python\tC++\nJava\tC#")
: Python    C++
: Java  C#
'''
# Görüldüğü üzere dizelerin arasına tab ve newline gibi komutlar eklemek için \ kullanırız.
# \ komutları tek stringde kombine edilebilir.
'''
fav_lang = "Python "
fav_lang2 = " Java"
fav_lang3 = " Rust "
stripped_fav_lang = fav_lang.rstrip() + fav_lang2.lstrip() + fav_lang3.strip()
nonstripped_fav_lang = fav_lang + fav_lang2 + fav_lang3
print(stripped_fav_lang)
print(nonstripped_fav_lang)
: PythonJavaRust
: Python  Java Rust
'''
# Pythonda çoğu zaman dizelerdeki boşluklardan kurtulmak isteyebilirsiniz. 
# String metodu boşlukları sağda, solda, yada tamamen silmenizi sağlayabilir.
# "Java " ile "Java" printte aynı gözükse de aslında Python onları farklı olarak algılar.
'''
name = " Arda"
name = name.strip()
print(name)
: Arda
'''
# Bir değişkene metod uygulayıp sonra aynı isimde değişkene eşitlemek yeni değişken üretmeden değişkeni güncellemeye yarar.
# Eğer metod name'e eşitlenmeden uygulanırsa bir işe yaramaz.

## Dizelerde SyntaxError
'''
message = 'One of Python's best strength...'
print(message)
:File "apostrophe.py", line 1 
:    message = 'One of Python's strengths is its diverse community.' 
:                            ^u
:SyntaxError: invalid syntax 
'''
# Dizelerde en çok karşımıza çıkan SyntaxError tırnağın yanlış kullanımıdır.
# Eğer stringin içinde stringi belirten türden bir kesme işareti kullanılırsa python invalid syntax hatası verir.
# Doğrusu eğer dizede ' kullanılacaksa dizeyi "" ile belirtmektir.
