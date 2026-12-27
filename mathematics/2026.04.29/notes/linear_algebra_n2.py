import matplotlib.pyplot as plt
import numpy as np

# Koordinat sistemini anlamamızı kolaylaştıran göstergeler ve ön ayarlar.
plt.figure(figsize=(5,5))
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.grid()

plt.axhline(0, color='black')
plt.axvline(0, color='black')

# Bir matrisin yarattığı dönüşümde 2D birimkarelerin şekilleri ve alanları değişime uğrar. Bu değişimin katsayısı ise
# bize o matrisin determinantını verir. Bir matrisin determinantı 2 ise, o matris uzayı her birim karenin alanını
# iki katına çıkaracak şekilde büküyor demektir. Python'da np.linalg.det(MATRİS) şeklinde bir matrisin determinantı
# alınabilir.
'''
A = np.array([[1, 3],[2, 4]])
detA = np.linalg.det(A)
print(detA)
'''
# Matrisin determinantının 0 olması durumunda o dönüşüm sonucunda birim karelerin alanı 0 olmuş yani uzayımız
# tek bir doğruya sıkışmış demektir. Bu durumda hangi vektörü seçerseniz seçin matris çarpımının sonucu tek bir 
# doğru olur.
'''
A = np.array([[4, 2],[2, 1]])
detA = np.linalg.det(A)
v = np.array([2,5])
t = v @ A
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="red")
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1)
plt.show()
print(detA)
'''
# Determinant tabi ki negatif de olabilir. Eğer bir matrisin determinantı negatifse matrisin oluşturduğu uzay ters
# çevrilir. Bir kağıdı ters çevirmek gibi. Negatif determinantın mutlak değeri ise 2D alan katsayısı görevi yapmaya
# devam eder.
'''
A = np.array([[2, -1],[1, -3]])
detA = np.linalg.det(A)
v = np.array([2,5])
t = v @ A
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="green")
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1)
plt.show()
print(detA)
'''
# 2D boyutlarda determinant bize birimkare alanın katsayısını verir. 3D uzayda ise 3 boyutlu determinant
# birim küpteki hacimin katsayısını verir. Determinant 3 ise matris tarafından bükülmüş uzayda birimküp'ün
# alanı eski halinden 3 kat büyüktür. Determinantın 0 olması, negatif olmasındaki kurallar da aynen geçerlidir.
# Yalnızca artık yön tayin etmek için 3 parmak kuralına başvurmanız gerekir.
'''
A = np.array([[2, -1],[1, -3]])
detA = np.linalg.det(A)
v = np.array([2,5])
t = v @ A
plt.quiver(0,0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color="green")
plt.quiver(0,0, t[0], t[1], angles="xy", scale_units="xy", scale=1)
plt.show()
print(detA)
'''
# İki matrisin çarpımının determinantı, bu iki matrisin ayrı ayrı determinantlarının çarpımına eşittir.
'''
A = np.array([[2, -1],[1, -3]])
detA = np.linalg.det(A)
B = np.array([[1, 0],[2, -3]])
detB = np.linalg.det(B)
detD = detA * detB
detAB = np.linalg.det(A @ B)
print(detD, detAB, sep="---")
'''