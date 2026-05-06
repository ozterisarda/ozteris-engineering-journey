import numpy as np

# Matematikte fonksiyonlar sayılar alıp sayılar veren hesap süreçleridir. Python'da iki değişkenin arasındaki işleme bağlı
# bir başka değişkeni ifade ederek basit bir fonksiyon yazabiliriz. 
'''
x = 5
y = -2
z = x + y
print(z)
'''
# Python'da fonksiyonları def kullanarak da oluşturabiliriz. 
'''
def f(x):
    return x**2
print(f(3))
'''
# Bir fonksiyonun limiti, fonksiyonun değişkeninin bir değere yaklaşırken fonksiyonun değerinin yaklaştığı nihai değerdir.
# Python'da bir fonksiyonun limitini hesaplamak için fonksiyonu döngüyle bir değere sağdan ve soldan yaklaşarak sonuçları 
# analiz eden bir sistem kurarız. Eğer sağ ve sol limit birbirine eşitse limit vardır, değilse yoktur.
'''
def f(x): # Bir fonksiyon tanımlıyoruz.
    return (1+x)/(x*2)
def l(func, x, a): # Limit fonksiyonu tanımlıyoruz ve parametre olarak limitini istediğimiz fonksiyon, x değeri ve yaklaşacağımız a değerini alıyoruz.
    e = 1e-9 # Epsilonu 0'a çok yakın olacak şekilde seçiyoruz.
    r_l = func(a + e) # a değerine sağdan epsilon kadar yaklaşıyoruz.
    l_l = func(a - e) # a değerine soldan epsilon kadar yaklaşıyoruz.
    if abs(r_l - l_l) < 1e-6: # Eğer soldan ve sağdan limit değerlerimiz birbirine çok yakınsa limit vardır ve o değerdir diyoruz.
        print(f"Limit: {round(r_l, 5)}")
    else:
        print("Limit yok veya süreksiz.") # Değilse limit yok veya süreksizdir diyoruz.
l(f, 2, 2) # Sonrasında ise limit hesaplayan fonksiyonumuzu çağırıyoruz.
'''
# Fonksiyon'da x'in x+h noktasına değiştiğini düşünelim, burdaki değişimin oranına ise türev denir.
'''
def f(x): # Fonksiyonu tanımlıyoruz.
    return x**2
def d(func,x): # Türevi hesaplamak için değişim oranı formülünü kullanıyoruz ve değişimi aşırı küçük tutuyoruz.
    return round((func(x+1e-8) - func(x))/(1e-8)*2) # Çıkan türevi yuvarladıktan sonra döndürüyoruz.
print(d(f, 2)) # f fonksiyonunun, x = 2 noktasındaki türevini yazdırıyoruz.
'''
# Örneklerde gördüğümüz gibi fonksiyonlar iç, içe biri diğerinin parametresi olacak şekilde yazılabilir.
'''
def f(x):
    return x**2
def g(x):
    return (2*x)**2
print(f(g(2)))
'''
# Birden fazla parametresi olan matematiksel fonksiyonlara çok değişkenli fonksiyonlar denir. Çok değişkenli 
# fonksiyonların türevlerini hesaplamak için kısmi türev kullanırız. Kısmi türevde bir değişkene göre türev alır
# ve diğer değişkenleri sabit kabul ederiz.
'''
def f(x, y):
    return (2*x)**2+y**3
def dx(func, x, y): 
    h = 1e-8
    return round((func(x + h, y) - func(x, y))/2*h)
def dy(func, x, y): 
    h = 1e-8
    return round((func(x, y + h) - func(x, y))/2*h)
print(dx(f, 2, 3), dy(f, 2, 3))
'''
# Bir çok değişkenli fonksiyonda en hızlı artış yönünü gösteren vektöre gradyan vektörü denir. Gradyan vektörünun
# x değeri fonksiyonumuzun x kısmı türevi, y değeri y kısmı türevidir. 
'''
def f(x, y):
    return (2*x)**2+y**3
def dx(func, x, y): 
    h = 1e-8
    return round((func(x + h, y) - func(x, y))/2*h)
def dy(func, x, y): 
    h = 1e-8
    return round((func(x, y + h) - func(x, y))/2*h)
g = np.array([dx(f, 2, 2), dy(f, 2, 2)])
print(g)
'''
# Birbirine bağlı fonksiyonların türevlerini almak için zincir kuralı kullanılır. Zincir kuralı kullanarak birbirine
# dolaylı olarak bağlı olan ama direkt olarak bağlı olmayan bir fonksiyon - değişken ikilisinin türevini alabiliriz.
'''
x = 2
u = x**2
f = (2*u)**3
df_du = 3*((2*u)**2)
du_dx = 2*x
df_dx = df_du * du_dx
print(df_dx)
'''
