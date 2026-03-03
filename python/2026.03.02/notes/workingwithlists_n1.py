### Working With Lists
## For Loop
'''
bands = ["Black Sabbath", "AC/DC", "R.E.M"]
for band in bands:
print(band)
: Black Sabbath
: AC/DC
: R.E.M
'''
# For Loop kullanmak için önce listemizi belirtmekle başlıyoruz ve sonrasında band adlı bir
# değişken for ile birlikte bands listemizdeki öğeleri teker teker kendi üstüne alıyor ve
# kullanıyor. Böylece alt alta listemizdeki isimler yazdırılıyor. 
'''
bands = ["Black Sabbath", "AC/DC", "R.E.M"]
for band in bands:
print(band + "is awesome band.")
: Black Sabbath is awesome band.
: AC/DC is awesome band.
: R.E.M is awesome band.
'''
# Gördüğünüz gibi for'un bu kolaylığını geçmiş alıştırmalardan biriyle birleştirdik ve
# listedeki tüm stringler için aynı cümleyi yazdırdık. Bunu milyon kere de yapabiliriz ve
# her seferinde cümleyi tekrar yazmamıza gerek kalmaz.

