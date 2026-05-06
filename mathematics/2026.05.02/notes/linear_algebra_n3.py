import matplotlib.pyplot as plt
import numpy as np

# Koordinat sistemini anlamamızı kolaylaştıran göstergeler ve ön ayarlar.
plt.figure(figsize=(5,5))
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.grid()

plt.axhline(0, color='black')
plt.axvline(0, color='black')

# Bir matrisin uzayda oluşturduğu etkiye tam ters etki oluşturan matrislere ters matris denir.
# Bir matris ile o matrisin ters matrisinin çarpımı uzayı etkilemeyen birim matrise (I) karışılık gelir.
# Çünkü by işlem aslında bir dönüşümü yaptıktan sonra o dönüşümün tersini uygulayarak her şeyi eski haline
# getirmekten ibarettir. Ayrıca bir matrisin tersinin bulunabilmesi için o matrisin determinantının 0 olmaması 
# gerekir. Python'da bir matrisin tersini almak için np.linalg.inv(MATRİS) kullanılır.
'''
A = np.array([[2, 1],[5, 3]])
A_inv = np.linalg.inv(A)
I = A @ A_inv
det_A = np.linalg.det(A)
if det_A != 0:
    print(A)
    print(A_inv)
    print(np.round(I)) # Kesin hesaplamadan kaynaklı gösterim hatasını gidermek için yuvarlama yapıyoruz.
'''
# Bir matrisin determinantı 0 olduğunda uzayın başka bir boyuta çöktüğünü biliriz. Uzay çöktükten sonra
# kalan bağımsız boyut sayısına rank, yol olan yani 0'a giden boyutların oluşturduğu uzaya null space denir.
'''
A = np.array([[1, 2], [2, 4]])
det_A = np.linalg.det(A)
rank_A = np.linalg.matrix_rank(A)
if det_A == 0:
    print("Determinant: "+str(det_A))
    print("Rank: "+str(rank_A))
'''
