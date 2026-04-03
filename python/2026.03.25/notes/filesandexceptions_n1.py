### Dosyalar ve Hata Ayıklama

## Dosyalar ile Çalışmak
'''
with open('pi_digits.txt') as file_object:
    contents = file_object.read()
    print(contents)
: 3.1415926535 
:   8979323846
:   2643383279
'''
# Python'da bir dosya ile çalışmak için önce o dosyaya erişmeniz yani o dosyayı
# açmanız gerekir. Bunu yapmak için open() fonksiyonunu kullanırız ve
# parantezin içine dosyamızın uzantılı ismini yazarız. Python bu kodu
# çalıştırdığımız dizini arar ve eğer bulursa open() fonksiyonu açtığımız dosyayı
# temsil eden bir nesne döndürür daha sonrasında ise as ile bu nesneyi bir değişkene
# tanımlarız. Daha sonrasında ise read() metoduyla daha önce file_object değişkeninde
# sakladığımız veriyi alır ve bir stringe dönüştürürüz. Dosyadaki veri ile bizim yazdırdığımız
# hali arasındaki tek fark stringimizin sonunda bir boşluk kalmasıdır. Bunu da rstrip()
# kullanarak çözebiliriz.
'''
with open('2026.03.25\\notes\\pi_digits.txt') as file_object:
    contents = file_object.read()
    print(contents.rstrip())
: 3.1415926535 
:   8979323846
:   2643383279
'''
# Bazen açmak istediğimiz dosya kodumuzla aynı dizinde olmayabilir. Farklı dizindeki dosyları 
# açmak ve kullanmak için open() fonksiyonunun içine dizinin tam konumunu gireriz.
'''
with open('2026.03.25\\notes\\pi_digits.txt') as file_object:
    for line in file_object:
        print(line.rstrip())
: 3.1415926535
:   8979323846
:   2643383279
'''
# Bundan önce dosyalardaki tüm bilgiyi tek seferde read() modülüyle okumayı öğrenmiştik.
# Bazen ise dosyanın içindeki bilgileri satır satır okumayı isteyebilirsiniz.
# for döngüsü kullanarak bir dosyanın içindeki bilgileri satır satır okuyabiliriz.
# Daha sonrasında ise yazdırırken ekstra boşluklardan kaçınmak için rstrip() kullanıyoruz.
