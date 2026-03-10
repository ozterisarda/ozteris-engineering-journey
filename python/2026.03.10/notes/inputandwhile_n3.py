'''
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "
active = True
session = 1
while active == True:
    message = input(prompt)
    if message != "quit":
        print(message)
    else:
        print("You typed 'quit'. The program is closing...")
        active = False
    if session == 5:
        print("You reach to the max session limit. The program is closing...")
        active = False
    
    session += 1
'''
# Flag mantığı while'ımızı durdurabilecek birden çok koşul var olduğunda kullanılabilir.
# Bazen bir programı durdurmak için quit yazılmasından daha karmaşık nedenler var olabilir.
# Misal üstteki gibi program birkaç kere yeniden başladıktan sonra sınıra ulaşabilir veya 
# sınıra ulaşmasa bile quit yazıldığı için kapanabilir. Flag sistemiyle while'ı flag'ın 
# durumuna bağlayıp kapanma durumlarını da bu duruma bağlayabilirsiniz.
'''
prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished. )"

while True:
    city = input(prompt)
    if city == "quit":
        break
    else:
        print("I'd love to go to "+city.title()+"!")
: Please enter the name of a city you have visited:
: (Enter 'quit' when you are finished.)
:: L.A
: I'd love to go to L.A!
:: Gaziantep
: I'd love to go to Gaziantep!
:: quit
'''
# Döngüyü bitirmek için kullanabileceğiniz bir diğer yöntem de break kullanmaktır.
# Break diğerlerinden farklı olarak döngüyü tam yazıldığı yerde kırar ve sonrasında gelen
# kodları yoksayar. Flag mantığındaki gibi break'i de koşullara bağlayarak programı sonlan-
# dırabilirsiniz. While True ise break yazılana kadar döngünün sonsuz devam etmesini sağlar.
# Break'i for loopunda da kullanabilirsiniz. Döngüyü kıracak ve tamamlanmasına izin
# vermeyecektir.
'''
current_number = 0
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue
    print(current_number)
: 1
: 3
: 5
: 7
: 9
'''
# Eğer döngümüzün bitmemesini ancak belli bir koşul sağlandığında sonraki kodları yok sayıp
# döngünün başa dönmesini istiyorsak continue kullanabiliriz. Continue bağlandığı koşul
# sağlandığında pythona sonraki kodları yoksayıp başa dönmesini söyler ve continue'den sonraki
# kodlar çalışmaz.

## While'ı Liste ve Sözlüklerle Kullanmak
'''
unconfirmed_users = ["brian","ellie","john"]
confirmed_users = []
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print("Verifying user: "+current_user.title())
    confirmed_users.append(current_user)
print("All confirmed users are: ")
for user in confirmed_users:
   print(user.title())
: Verifying user: John
: Verifying user: Ellie
: Verifying user: Brian
: All confirmed users are:
: John
: Ellie
: Brian
'''
# For döngüsü liste içinde işlem yapmak için yararlıdır ancak bir listeyi for döngüsü içinde
# değiştirmemeliyiz. Çünkü bunu yaparsak python'un listeyi takip etmesi zorlaşacaktır.
# Bunun için while döngüsü kullanabiliriz, while yardımıyla bir listeyi dolanmak ve işlem
# yapmak daha sonra incelemek ve raporlamak için çok sayıda girdi toplamamıza, depolamamıza
# ve organize etmemize olanak tanır.
'''
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)
while "cat" in pets:
    pets.remove("cat")
print(pets)
: ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
: ['dog', 'dog', 'goldfish', 'rabbit']
'''
# Misal eğer spesifik bir tür veriyi listeden silmek istersek while kullanabiliriz.
# Yukarıdaki gibi while koşulumuzu listenin içinde o spesifik veriyi tutması yapar ve 
# loop'un eylemi olarak o spesifik veriyi silmesini söylersek o veri silinene kadar
# loop dönecektir.
'''
responses = {}
active = True
while active:
    name = input("What is your name? ")
    response = input("Which mountain would you like to climb someday? ")
    responses[name] = response
    repeat = input("Would you like to let another person respond? (yes/ no): ")
    if repeat == "no":
        active = False
print("--- Poll Results ---")
for name, response in responses.items():
    print(name.title()+"'s response is "+response.title()+".")
: What is your name?
:: Arda
: Which mountain would you like to climb someday?
:: Everest
: Would you like to let another person respond? (yes/ no): 
:: no
'''
