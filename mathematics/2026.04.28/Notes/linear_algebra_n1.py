import matplotlib.pyplot as plt
import numpy as np

# Koordinat sistemini anlamamızı kolaylaştıran göstergeler ve ön ayarlar.
plt.figure(figsize=(5,5))
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.grid()

plt.axhline(0, color='black')
plt.axvline(0, color='black')

# Bir vektör oluşturuyoruz np.array([vektörx, vektöry]) ve bu vektörü göstermek için 0, 0 yani orijinden başlayıp
# vektörümüzün x ve y koordinatlarına giden bir ok çizdiriyoruz plt.quiver(başlangıçx, başlangıçy, vektörx, vektöry). Sonrasında
# ise plt.show() fonksiyonu ile vektör uzayımızı gösteriyoruz.
'''
v = np.array([1, 2])
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1)
plt.show()
'''
# Şimdi ise iki vektör oluşturup bunların toplayalım ve yeni bir vektöre çevirelim. Sonrasında ise uç uca ekleme yönteminin
# gösterimini yapalım.
'''
v = np.array([1, 2])
w = np.array([3, -1])
t = v + w
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1)
plt.quiver(v[0], v[1], w[0], w[1], angles="xy", scale_units="xy", scale=1)
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1, color="red")
plt.show()
'''
# Vektörler bir skaler sayıyla çarpılabilir. Aşağıda bir vektörü çizip daha sonrasında ise skaler sayılarla çarpıp yeniden
# çiziyoruz. Ayrıca vektörleri negatif ve ondalıklı sayılarla da çarpabiliriz. Negatif sayılarla çarpmak vektörü ters çevirir,
# ondalıklarla çarpmak vektörü küçültür. Bu vektörü uzatma, sıkıştırma, yön değiştirme işlemine scaling denir. 
'''
v = np.array([1.0 , 1.0])
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1)
v *= 2
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="green")
v *= 1/4
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="blue")
v *= -1
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="red")
plt.show()
'''
# Vektörleri skalerlerle çarptığımız ve onları topladığımız denklemlere lineer kombinasyon denir. Lineer kombinasyon kullanarak
# boyut kapsamına göre uzayı doldurabilen vektörler oluşturabiliriz. Lineer kombinasyon, bir vektörü denklem şeklinde 
# ifade etmektir.
'''
v = np.array([2.0, 1.0])
w = np.array([3.0, 0])
a = 2
b = -1
t = a*v + b*w
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1)
plt.show()
'''
# Bazen uzay bükülebilir, matrisler ise uzayın nasıl büküldüğünü
# formülize eder. Uzay büküldükten sonra bükülmeden önce var olan vektörlerimizin bükülen 
# uzayda ne anlam ifade ettiklerini matrislerle lineer transformasyon yaparak buluruz. Pythonda transformasyon yapmak için
# MATRİS @ vektör kullanılır. Matrisler fonksiyonlara benzerler, çarpılan vektörü uzayın bükümüne göre değiştirerek yeni
# bir vektör olarak çıkrarır.
'''
A = np.array([[0, 1],[-1,0]])
v = np.array([1, 0])
t = A @ v
print(t)
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1)
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1, color="green")
plt.show()
'''
# Bir vektörü üst üste iki matris ile transforme etmek için önce biriyle, sonra diğeriyle çarpmak yerine iki matrisi birbiriyle
# çarpıp bu yeni oluşan matrisle vektörü transforme edebiliriz. İki matrisi çarpmak demek matrislerin uzayda yarattığı 
# dönüşümleri üst üste uygulamak ve bunu yeni bir dönüşüm matrisi olarak saklamak demektir. Pythonda iki matrisi çarpmak için
# MATRİS @ MATRİS formatı kullanılabilir. Ayrıca önemli bir not; matris çarpımında matrislerin yerleri çok önemlidir.
# A @ B ve B @ A farklı sonuçlar verir.
'''
v = np.array([1, 1])
A = np.array([[0,1],[-1,0]]) # 90' döndürme matrisi
B = np.array([[1,0],[1,1]]) # Shear matrisi
C = A @ B
t = C @ v
print(C)
print(t)
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1)
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1, color="green")
plt.show()
'''