'''
file_name = "2026.03.28/notes/pi_digits.txt"
with open(file_name) as file_object:
    lines = file_object.readlines()
for line in lines:
    print(line.rstrip())
: 3.1415926535
:   8979323846
:   2643383279
'''
# With ile dosya açtığımızda dosyadaki bilgiler yalnızca with bloğunun içinde
# döndürülebilir. Eğer with dışında da bu bilgilerle çalışmak istiyorsak,
# dosyalardan okuduğumuz bilgiyi satır satır her satır bir liste elemanı olacak
# şekilde listeye çevirebilir ve bu listeyi kullanabiliriz. Bunu yaparken ise
# readlines() metodunu kullanırız bu metod dosyanın her satırını teker teker okuyarak
# listede depolar.
'''
file_name = "2026.03.28/notes/pi_digits.txt"
with open(file_name) as file_object:
    lines = file_object.readlines()
pi_string = ""
for line in lines:
    pi_string += line.strip()
print(pi_string)
print(len(pi_string))
: 3.141592653589793238462643383279
: 36
'''
# Gördüğünüz gibi bir dosyanın bilgilerini okuyup bir liste içinde sakladıktan sonra
# o bilgileri istediğimiz gibi işleyebiliriz. Bilgileri tek bir string'e çevirebilir,
# daha sonrasında ise o string'in uzunluğuna bakabiliriz. Böylece dosyanın içindeki
# bilgi kaç karakterden oluşuyormuş öğrenebilir ve satırlara bölünmüş bir bilgiyi
# tek satırda görebiliriz. Ayrıca bir not olarak Python açtığınız dosyalardaki
# tüm karakterleri string olarak düşünür, eğer dosyadan çektiğiniz sayısal değerlerle
# işlem yapmak istiyorsanız float() yada int() fonksiyonu kullanarak sayısal hale
# getirmelisiniz.

file_name = "2026.03.28/notes/pi_1_million.txt"
with open(file_name) as file_object:
    lines = file_object.readlines()
pi_string = ""
for line in lines:
    pi_string += line.strip()
birthday = input("Enter your birthday(mmddyy): ")
if birthday in pi_string:
    print("Your birthday is contained in Pi!")
else:
    print("Your birthday is not contained in Pi.")


