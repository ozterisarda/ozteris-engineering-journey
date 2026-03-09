## Modulo Operatörü
'''
print(4%3)
print(5%3)
print(6%3)
: 1
: 2
: 0
'''
# Modulo (%) operatörü pythonda kalansız bölüm yapmaya yarayan bir işlem mekanizmasıdır.
# % kullanarak bir sayıyı bir sayıya bölebilir ve sonucunda kalanı yazdırabilirsiniz. Üstte
# gösterildiği gibi bu operatör x%y'de x'i, y'ye böler ve kalanı yazdırır.
# Eğer bir sayı diğer sayıya tam bölünüyorsa modulo 0 çıkacaktır. Bu durumu bir sayının çift
# mi yoksa tek mi olduğunu belirlemek için kullanabiliriz.
'''
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print("\nThe number "+str(number)+" is even.")
else:
    print("\nThe number "+str(number)+" is odd.")
: Enter a number, and I'll tell you if it's even or odd:
:: 6
: The number 6 is even.
'''
# Çift sayılar her zaman 2'ye kalansız bölünür eğer kalan 0 değilse sayı tektir. Bu mantıkla
# üstteki örnekte tek çift sayı ayrımı yapabildik.

## While'a Giriş
'''
current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1
: 1
: 2
: 3
: 4
: 5
'''
# For döngüsü bir veri koleksiyonundaki her veri için bir kere çalışır, while ise yazılan
# koşul doğru olduğu sürece çalışır.
'''
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "
message = ""
while message != "quit":
    message = input(prompt)
    if message != "quit":
        print(message)
: Tell me something, and I will repeat it back to you:
: Enter 'quit' to end the program.
:: Hello!
: Hello!
:: Selam!
: Selam!
:: quit
'''
# Eğer while koşulunu kullanıcının belirleyebileceği bir değer yaparsak programın ne zaman
# kapanacağına kullanıcı karar verebilir. Günlük hayattaki çoğu durum da böyle çalışır. 
# Programların ne zaman sonlanacağına biz karar veririz. While'ın koşulu biz ne zaman
# istersek o zaman sağlanmaz ve while durur.
