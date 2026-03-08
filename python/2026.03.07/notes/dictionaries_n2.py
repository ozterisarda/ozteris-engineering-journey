## Liste ve Sözlüklerde Yuvalama
'''
alien_0 = {"color": "red", "points": 5}
alien_1 = {"color": "green", "points": 10}
alien_2 = {"color": "blue", "points": 15}

aliens = [alien_0, alien_1, alien_2]
for alien in aliens:
    print(alien)
: {'color': 'red', 'points': 5}
: {'color': 'green', 'points': 10}
: {'color': 'blue', 'points': 15}
'''
# Pythonda listeleri listelerin içinde, sözlükleri listelerin, listeri sözlüklerin hatta
# sözlükleri sözlüklerin içinde saklayabilirsiniz. Buna yuvalama denir ve yukarıda bir listede
# sözlüklerin depolandığını görüyorsunuz.
'''
aliens = []
for a in range(30):
    new_alien = {"color":"red", "points":5}
    aliens.append(new_alien)
for alien in aliens[:10]:
    print(alien)
print("Total number of aliens: "+str(len(aliens)))
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: {'color': 'red', 'points': 5}
: Total number of aliens: 30
'''
# Yukarıdaki gibi for kullanarak bir sözlüğü istediğimiz kadar üretip liste içinde saklaya-
# bilir ve sonrasında o liste ve modüllerimiz aracılığıyla sözlükleri görüntüleyebilir veya
# kaç tane sözlük olduğuna bakabiliriz. Üretilen sözlüklerin hepsi aynı özellikleri taşısa da
# python hepsini ayrı, özel obje olarak tutar.
'''
aliens = []
for a in range(30):
    new_alien = {"speed":"slow","color":"red", "points":5}
    aliens.append(new_alien)
for alien in aliens[:3]:
    if alien["color"] == red:
        alien["speed"] = "medium"
        alien["color"] = "yellow"
        alien["points"] = 10
for alien in aliens[:5]:
    print(alien)
print("Total number of aliens: "+str(len(aliens)))
: {'speed': 'medium', 'color': 'yellow', 'points': 10}
: {'speed': 'medium', 'color': 'yellow', 'points': 10}
: {'speed': 'medium', 'color': 'yellow', 'points': 10}
: {'speed': 'slow', 'color': 'red', 'points': 5}
: {'speed': 'slow', 'color': 'red', 'points': 5}
: Total number of aliens: 30
'''
# Üstteki oluşturduğumuz liste içindeki sözlüklerin belli bir kısmıyla alakalı işlem yapabiliriz.
# Gördüğünüz gibi listemizdeki sözlüklerin ilk birkaçında belli bir özelliği aramak koşuluyla
# bir değişim yapıyoruz. Daha sonra listeyi yazdırdığımızda istediğimiz kısmın değiştiğini geriye
# kalanının aynı kaldığını görebiliriz.
'''
pizza = {
    "crust":"thick",
    "toppings": ["mushrooms","extra cheese"],
}
print("You ordered "+pizza["crust"]+" crust pizza with "+
    "the following toppings:"
)
for topping in pizza["toppings"]:
    print(topping.capitalize())
: You ordered thick crust pizza with the following toppings:
: Mushrooms
: Extra cheese
'''
# Pythonda bir listeyi sözlük içine yerleştirebiliriz demiştik. Bunu temel olarak bir anahtara
# birden fazla değer vermek istediğimizde yaparız. Yukarıda gördüğünüz gibi bir anahtarın
# değeri olarak bir liste tanımlıyoruz ve daha sonrasında bu anahtarın içindeki listeyi for
# yardımıyla yazdırıyoruz.
'''
favorite_languages = {
    "jen":["python","ruby"],
    "sarah":"c",
    "edward":["ruby","go"],
    "phil":["python","haskell",]
}
for name, languages in favorite_languages.items():
    print()
    if len(languages) == 1:
        print(name.title()+"'s favorite language is:")
    else:
        print(name.title()+"'s favorite languages are:")
    for language in languages:
        print(language.title())
: Jen's favorite languages are:
: Python
: Ruby
:
: Sarah's favorite language is:
: C
: 
: Edward's favorite languages are:
: Ruby
: Go
: 
: Phil's favorite languages are:
: Python
: Haskell
'''
# Aynı sözlük içinde liste mantığıyla birden çok cevap içeren anket sözlüklerini de oluşturup
# anahtar başına düşen birden çok değeri döndürebiliriz. Ayrıca anahtarın karşılığına gelen
# değer sayısına bağlı olarak farklı çıktılar da üretebiliriz. Ek not olarak sözlük ve listeleri
# çok derin iç içe geçirmemelisiniz. Çoğu zaman daha kolay bir çözüm yolu vardır.
'''
users = {
    "aeinstein": {
        "first":"albert",
        "last":"einstein",
        "location":"berlin",
    },
    "mcuriu": {
        "first":"marie",
        "last":"curie",
        "location":"paris",
    },
    "aözteriş": {
        "first":"arda",
        "last":"özteriş",
        "location":"kocaeli",
    },
}
for username, user_info in users.items():
    print("Username: "+username)
    full_name = user_info["first"]+" "+user_info["last"]
    print("Full name: "+full_name.title())
    print("Location: "+user_info["location"].title())
    print()
: Username: aeinstein
: Full name: Albert Einstein
: Location: Berlin
: 
: Username: mcuriu
: Full name: Marie Curie
: Location: Paris
: 
: Username: aözteriş
: Full name: Arda Özteriş
: Location: Kocaeli
'''
# Pythonda sözlüklerin içinde sözlükler saklamak da mümkün demiştik. Yukarıda gördüğünüz gibi
# Sözlüklerin içinde sözlükler saklayabilir ve böylece misal kullanıcı verilerini saklayabilir,
# sonrasında ise kolayca bu verilere erişebiliriz. Böylece ilk sözlüğümüzün değeri başka bir
# sözlük, iç sözlüğümüzün değeri ise kullanıcının bilgileri olur. 
 


