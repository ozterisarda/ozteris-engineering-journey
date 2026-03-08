### Input and While
## input() Fonksiyonu
'''
message = input("Tell me something, and I will repeat it back to you: ")
print(message)
: Tell me something, and I will repeat it back to you:
:: Hello Everyone!
: Hello Everyone!
'''
# Python'da input() fonksiyonunu kullanarak kullanıcıdan bir giriş alabilir ve bu girişi
# inputun başına yazdığınız değişkende saklayabilir, daha sonrasında ise o değişkeni
# kullanarak işlem yapabilirsiniz.
'''
message = "If you tell us who you are, we can personalize the messages you see."
message += "\nWhat is your name? "
name = input(message)
print("\nHello, "+name.title()+"!")
: If you tell us who you are, we can personalize the messages you see.
: What is your name?
:: Arda
: Hello, Arda!
'''
# Bazen input sorularınız çok uzun olabilir, bu durumu çözmek için inputta yazacağımız şeyi
# bir değişkene saklıyor ve o değişkeni istediğimiz kadar cümleyle büyütüyoruz. Daha sonra ise
# inputun içine bu değişkeni yazabilirsiniz.

height = input("How tall are you in inches? ")
height = int(height)

if height >= 36:
    print("\nYou are tall enough to ride.")
else:
    print("You'll be able to ride when you're a little bir older.")
    
