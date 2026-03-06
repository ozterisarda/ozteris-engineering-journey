### Sözlükler
## Basics
'''
alien_0 = {"color": "green", "points": 5}
print(alien_0["color"])
print(alien_0["points"])
: green
: 5
'''
# Sözlükler içerisinde birden fazla bilgi tutabilen ve anahtarlar yoluyla bu bilgiye erişilebi-
# linen yapılardır. Sözlüklerin yapısı "sözlük = {anahtar: değer}" şeklindedir.
# Listeden index ile değer çağırdığımız gibi burda da anahtar ile değer
# çağırabiliriz. Bİr anahtarın değeri string, sayı, liste hatta başka bir dictionary olabilir.
'''
alien_0 = {"color": "green", "points": 5}
print(alien_0["color"].capitalize()+" alien is dead.")
print("You just earned "+str(alien_0["points"])+" points.")
: Green alien is dead.
: You just earned 5 points.
'''
# Yukarıda sözlüğün bir düşmanın bilgilerini içerdiği bir oyun öğrneğği görüyoruz. Sözlükler
# bunun gibi birçok bilgi depolama sisteminde kullanılabilir.
'''
alien_0 = {"color": "green", "points": 5}
print(alien_0)
alien_0["name"] = "George"
alien_0["surname"] = "Alienson"
print(alien_0)
: {'color': 'green', 'points': 5}
: {'color': 'green', 'points': 5, 'surname': 'Alienson', 'name': 'George'}
'''
# Sözlükler dinamik yapılardır ve herhangi bir zamanda sözlüğün içine yeni bir element
# ekleyebilirsiniz. Bunu yapmak için "sözlüğünadı[yeni key] = yeni değer" yapısını kullanıyoruz.
# Böylece sözlüğünüzüze key:değer çiftiniz eklenecektir.
'''
alien_0 = {}
alien_0["name"] = "Arda"
alien_0["surname"] = "Özteriş"
print(alien_0)
: {'name': 'Arda', 'surname': 'Özteriş'}
'''
# Boş bir sözlük üstte anlattığımız prensiple baştan doldurulabilir. Genellikle kullanıcı
# tabanlı sağlanan bilgileri depolarken boş sözlüklerle başlarsınız.
'''
alien_0 = {"color": "green"}
print(alien_0["color"])
alien_0["color"] = "yellow"
print(alien_0["color"])
: green
: yellow
'''
# Sözlükler dinamiktir demiştik. Sözlükteki bir anahtarın değerini değiştirmek için ise
# "sözlükadı[anahtar] = yenideğer" yapısı kullanabilirsiniz. Böylece anahtarın
# değeri değişecektir.
'''
alien_0 = {"x position": 0, "y position": 20, "speed": "medium"}
print("Original x position: "+str(alien_0["x position"]))

if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3
new_x = alien_0["x position"] + x_increment

alien_0["x position"] = new_x
print("New x position: "+str(alien_0["x position"]))
: Original x position: 0
: New x position: 2
'''
# Üstteki gibi bir yapı kurarak bir karakterin konumunu ve hızını depolayabilir. Sonrasında
# ise konum ve hız'ı birbirine bağlayarak hıza göre konum değişiminin çok ilkel bir simül-
# asyonunu yapabilirsiniz.
'''
alien_0 = {"color": "red", "points": 20}
print(alien_0)
del alien_0["color"]
print(alien_0)
: {'color': 'red', 'points': 20}
: {'points': 20}
'''
# Sözlükteki bir key:değer çiftine artık ihtiyacınız kalmadığında "del sözlükadı[anahtar]" 
# yapısını kullanarak o çifti silebilirsiniz.
'''
fav_lang = {
    "sarah":"python",
    "jen":"c",
    "edward":"ruby",
    "phil":"python"
}
print(
    "Sarah's favorite language is " +
    fav_lang["sarah"].title() + "."
)
: Sarah's favorite language is Python.
'''
# Sözlükler sadece farklı değerleri değil farklı anahtarlar için benzer değerleri depolamak
# içinde kullanılabilir. Özellikle yukarıdaki örnekteki gibi aynı cevapları içerebilen
# anket bilgilerini rahatlıkla depolayabilir ve erişebilirsiniz.

## Sözlükleri Döngülerle Kullanmak
'''
user_0 = {
    "username": "adios",
    "first_name": "Arda",
    "last_name": "Özteriş"
}
for key, value in user_0.items():
    print(key+",", value)
: username, adios
: first_name, Arda
: last_name, Özteriş
'''
# Sözlükler birkaç elementten meydana gelebileceği gibi milyonlarca bilgi de tutabilir. Bu
# yüzden çok büyük sözlükleri dolaşmak için loopları kullanırız. Sözlüklerde loop kullanmak için
# listelerden farklı olarak for'da iki değişken belirlemeli ve sözlüğümüzü önce items() modülü
# yardımıyla key:value formatından key, value formatına çevirmeliyiz. Böylece her döngü başa
# döndüğünde sonraki key:value çifti key, value değişkenlerine atanacak ve döngü içindeki kodlara
# yerleşecektir.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
for name, language in fav_lang.items():
    print(name.title()+"'s favorite programming language is "+language.title()+".")
: Jen's favorite programming language is Python.
: Sarah's favorite programming language is C.
: Edward's favorite programming language is Ruby.
: Phil's favorite programming language is Python.
: Arda's favorite programming language is C.
: Enes's favorite programming language is Python.
: Ted's favorite programming language is Python.
'''
# Gördüğünüz gibi aynı değerleri içeren birden fazla anahtarlı sözlükleri de kolayca
# döndürebilir ve print ifadelerini yazmakta zaman kazanmakta kullanabiliriz.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
for name in fav_lang.keys():
    print(name)
: jen
: sarah
: edward
: phil
: arda
: enes
: ted
'''
# Bir sözlükteki sadece anahtarları döndürmek istediğimizde key() modülünü kullanırız. Böylece
# sözlükteki sadece anahtarlar döndürülür ve tahmin edebileceğiniz gibi artık for'un içinde
# iki değil tek değişken işimizi çözecektir. keys() modülüyle yaptığımız şey aslında sadece
# sözlüğün ismini yazarak alacağımız dönütle aynıdır ancak keys() kullanmak okunabilirliği 
# arttırabilir.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
friends = ["arda","enes","ted"]

for name in fav_lang:
    if name in friends:
        print("Hi "+name.title()+
        ", I see your favorite language is "+
        fav_lang[name].title()+"!"
        )
: Hi Arda, I see your favorite language is C!
: Hi Enes, I see your favorite language is Python!
: Hi Ted, I see your favorite language is Python!
'''
# Üstteki örnekteki gibi bir sözlükteki belli bir zümreyi içeren farklı bir listeyle
# birlikte kullanarak anketin içindeki o belirli zümreye işlem uygulayabiliriz.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
if "erin" not in fav_lang.keys():
    print("Erin, please take our poll!")
: Erin, please take our poll!
'''
# Ayrıca yukarıdaki gibi sözlüğümüzde olmayan bir anahtarı tespit edip ona özel bir 
# uygulama yapabiliriz. Yani keys() moodülü sadece loop için değildir. Sözlükteki
# anahtarların bir listesini döndürür.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
for name in sorted(fav_lang.keys()):
    print(name.title()+", thank you for taking a poll.")
: Arda, thank you for taking a poll.
: Edward, thank you for taking a poll.
: Enes, thank you for taking a poll.
: Jen, thank you for taking a poll.
: Phil, thank you for taking a poll.
: Sarah, thank you for taking a poll.
: Ted, thank you for taking a poll.
'''
# Normal şartlarda bir sözlüğü döndürdüğünüzde key:value çiftlerinizin sözlüğü 
# yazdığınız sırayla gelmesini beklersiniz. Ancak eğer sorted() fonksiyonunu kullanırsanız
# tüm anahtar veya değerler alfabetik sırayla döndürülecektir.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
for language in fav_lang.values():
    print(language.title())
: Python
: C
: Ruby
: Python
: C
: Python
: Python
'''
# Eğer bir sözlükteki değerlerle ilgileniyorsanız keys() örneğinde gördüğümüz gibi
# bu sefer de values() metodunu kullanarak bir sözlüğün değerlerini döndürebilirsiniz.
# values() fonksiyonu bir sözlüğün değerlerini içeren bir liste döndürür esasında.
# Böylece kolayca anahtarlarından bağımsız olarak değerlerle çalışabilirsiniz.
'''
fav_lang = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
    "arda": "c",
    "enes": "python",
    "ted": "python",
}
for language in set(fav_lang.values()):
    print(language.title())
: C
: Ruby 
: Python
'''
# Bir sözlüğün değerlerini yazdırdığımızda büyük sözlüklerde özellikle benzer değerlerin
# bulunduğu sözlüklerde çok fazla tekrar olduğunu farkederiz. Yani bin tane x değeri
# içinde birkaç tane y değerini tespit etmek zorlaşır. Bunu çözmek için set() fonksiyonunu
# kullanabiliriz. Sözlüğümüzün değerlerini values() modülüyle döndüren kısmı set() fonksiyonu
# içine alarak onu bir kümeye dönüştürürüz. Kümelerin özelliği tekrara yer vermemeleridir.
# Bir listeyi küme yaptığınızda küme tekrarları siler ve geriye benzersiz değerleri içeren
# bir liste bırakır. Böylece çok tekrarlı sözlüğümüzün değerler kısmındaki farklı değerleri açıkca 
# görebiliriz.
