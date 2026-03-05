## If'i Listelerle Birlikte Kullanmak
'''
req_top = ["mushrooms","green peppers","extra cheese"]
storage = ["mushrooms", "tomato sauce", "extra cheese"]
for b in req_top:
    if b in storage:
        print(b+" "+"is adding...")
    else:
        print("Sorry about that, we run out off"+" "+b)
print("Your pizza is ready!")
: mushrooms is adding...
: Sorry about that, we run out off green peppers
: extra cheese is adding...
'''
# Sistemlerimizde farklı durumlara doğru tepkileri verebilmek için if kullanırız.
# Yukarıdaki gibi iki listeden alınan verileri baz alarak kullanıcıya bir çıktı veriyoruz.
'''
req_top = []
if req_top:
    for req_ite in req_top:
        print("Adding "+req_top+".")
    print("\nFinished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")
: Are you sure you want a plain pizza?
'''
# İşlemimizi gerçekleştirmeden önce işlemi ilgilendiren listenin boş olup olmadığını kontrol etmek
# çok işlevseldir. Eğer if yazıp koşul yerine listenin adını yazarsanız listede en az bir ele-
# ment varsa True cevabı gönderecek ve for çalışmaya başlayacaktır. Ancak lsite boşsa false
# gönderecek ve else'in kodları çalışacak. Böylece işlemleri boşu boşuna yapmadan önce kontrol
# etmiş oluruz.
