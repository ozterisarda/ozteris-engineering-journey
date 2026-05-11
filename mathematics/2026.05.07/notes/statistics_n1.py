import matplotlib.pyplot as plt
import numpy as np


# Belli bir datadaki verilerin sonuç olasılıklarını depolayan ve bunları gösteren grafiklere histogram denir.
# Python'da histogram oluşturmak için Mathplotlib'in metodlarından biri olan .hist(DATA, BÖLME SAYISI) kullanılabilir.
'''
data = np.random.normal(0, 1, 1000)
plt.hist(data, bins=100)
plt.show()
'''
# Ortalamanın bir çan eğrisi oluşturuğu olasılık dağılımlarına normal dağılım denir. Normal dağılımda olaslık ortalama
# üzerine yoğunlaşır ve ortalamadan uzaklaştıkça azalır. Normal dağılım yaratmak için bilmemiz gerekenler ortalama, 
# standart sapma ve varyans(standart sapmanın karesi)'tır. Bir normal'in standart sapması eğrinin ne kadar geniş
# olması gerektiğini anlatır. Eğrinin genişliği ise eğrinin ne kadar uzun olacağını belirler.
#  Python'da normal bir veri oluşturmak için np.random.normal(ORTALAMA=, STANDART SAPMA=, ÖLÇEK=) kullanılır. 
'''
data = np.random.normal(loc=0, scale=4, size=100000) # İlk datamız, standart sapması yüksek, eğri geniş ve alçak.
data2 = np.random.normal(loc=0, scale=1, size=100000) # İkinci datamız, standart sapması düşük, eğri dar ve yüksek.
plt.hist(data, density=True, bins=500, color="red") 
plt.hist(data2, density=True, bins=500, color="blue")
plt.show()
'''