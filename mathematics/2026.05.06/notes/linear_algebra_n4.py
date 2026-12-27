# Bir vektörü farklı bir koordinat sisteminde göstermek için baz değişimi kullanabiliriz. Baz değişimi sonucu
# ortaya çıkan vektörümüz; standart bazda yazılmış vektörümüzle, yeni bazı temsil eden matrisimizin tersiyle 
# çarpımı ile yapılır. Ayrıca baz değişimi matrisler için de yapılabilir. Matris üzerinde baz değişimi yapmak için
# Yeni baz matrisimiz ile eski bazda yazılmış matrisimizi çarpıp yeni baz matrisimizin tersiyle bidaha çarparız.
'''
import numpy as np

# Eski baz'da yazılmış vektör.
v = np.array([2, 3])
# Yeni baz vektörlerimiz.
b1 = np.array([1, 1])
b2 = np.array([1, -1])
# Şimdi yeni baz vektörlerimizden baz dönüşüm matrisimizi yapıyoruz. 
P = np.column_stack((b1, b2))
# Bu baz matrisinin tersiyle, klasik vektörümüzü çarparak o vektörün yeni bazdaki görünümünü alıyoruz. 
v_new = np.linalg.inv(P) @ v
print("Yeni sistemde v vektörü: "+str(v_new))
# Şimdi ise klasik koordinat sisteminde bir matris oluşturuyoruz. 
A = np.array([[2, 1], [1, 3]])
# Bu matrisin yaptığı işlemi yeni koordinat sisteminde görünümünü alıyoruz. 
A_new = np.linalg.inv(P) @ A @ P
print("Yeni sistemde A matrisi: "+str(A_new))
'''
# Bir matrisin yarattığı dönüşümlerde yönleri değişmeyen, sadece büyüklükleri değişen vektörler vardır. Bu
# vektörler kendi spanlardından çıkmazlar ve bunlara eigenvectors denir. Eigenvectors'un değişimden sonra ne 
# kadar sıkışıp uzadığını tutan skalerlere ise eigenvalues denir. Eigenvector'lere matrisin etkisi sadece
# eigenvalue ile çarpımı kadardır, yön değişimi olmaz yani denklemimiz; "Matris @ Eigenvector = Eigenvalue @ Eigenvecor"dir.

import numpy as np

# İlk olarak uzayı değiştiren matrisimizi yazıyoruz.
A = np.array([[2, 1],[1, 2]]) 
# Şimdi ise bu matrisin eigenvalues ve eigenvectorslerini buluyoruz ve yazdırıyoruz.
eigvals, eigvecs = np.linalg.eig(A)
print(eigvals)
print(eigvecs)
# Şimdi ise ilk eigenvector ve ilk eigenvalue'yi alıp denklemi sağlayığ sağlamadıklarını kontrol ediyoruz. 
v = eigvecs[:, 0] # İlk eigenvector.
lamb = eigvals[0] # İlk eigenvalue.
right = A @ v # Denklemin sağı. 
left = lamb * v # Denklemin solu.
print(f"Denklemin solu: {left}")
print(f"Denklemin sağı: {right}")



        
            
        


