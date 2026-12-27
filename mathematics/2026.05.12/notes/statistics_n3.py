import matplotlib.pyplot as plt
import numpy as np
import statistics as st
import random

# Önceki mean hata simülasyonumuzda population özelliklerini bildiğimizi varsayarak hata hesaplamıştık. Ancak gerçek hayatta
# kimse population verilerini bilemez ve tahminlerimiz üzerinden işlem yaparız. Gerçek hayatta mean hata hesabı yaparken ise
# basitçe gerçek - tahmin yapmak yerine standart error kullanırız. Standart error, tahmini sapmamızı yaptığımız tahmin sayısının
# kareköküne böldüğümüzde ortaya çıkar ve tahminimizin ne kadar hatalı olduğunu gösterir. Standart error mean hesapları için
# geçerlidir, std ve variation hesabı yapamaz.
'''
true_mean = random.randint(0, 200) # Gerçek ortalama.
true_sigma = random.randint(0, 50) # Gerçek sapma.
population = np.random.normal(true_mean, true_sigma, 100000) # Gerçek hayattaki veri (bilmiyoruz normalde).
n = 0
errors = []
for a in range(5000): # Hatanın düşüşünü gösteren simülasyon döngüsü.
    n += 1
    sample = np.random.choice(population, size=n, replace=False)
    sample_mean = np.mean(sample)
    sample_sigma = np.std(sample, ddof=1)
    s_error = sample_sigma / np.sqrt(n)
    errors.append(s_error)
    print(f"Sample Mean: {sample_mean} | Standart Error: {s_error}")
guess_mean = round(sample_mean)
print(f"Guess: {guess_mean}, Reality: {true_mean}")
plt.axhline(y=0, color="red", linestyle="--", label="0") # 0 referansı.
plt.plot(errors, color="blue") # Hata grafiği.
plt.show()
'''
# Birbirlerine bağlı verilerin eğlimlerine coveriance denir. İki bağımlı verinin coveriance'ı negatif ise
# verilerden biri artarken diğeri azalır, pozitifse ikisi de artar yada azalır, 0 veya 0'a yakınsa bağımlı
# değildirler. Python'da covariance hesaplamak için np.cov() fonksiyonu kullanılır ancak bu fonksiyon
# bize iki verinin hem variance'larını hem de covariance'larını içeren bir matris verir. Bu matristen
# covariance'ları çekmek için fonksiyondan ortaya çıkan matristen [0, 1] noktalarındaki veriyi çekeriz.
'''
np.random.seed(42) # Her ölçümde farklı random vermesin diye seed giriyoruz.
vals = []
for _ in range(1000):
    x = np.arange(1, 101)
    y = -x*0 + np.random.normal(0, 5, size=100) # x ve y tamamen aynı olmasın diye y'ye küçük gürültü ekliyoruz.
    cov_xy = np.cov(x, y)[0, 1]
    vals.append(cov_xy) 

print(f"Covariance: {np.mean(vals)}")
'''
# İki verinin ilişkisinin durumunu ölçmüştük. İki verinin ilişkisinin gücünü ölçmek de mümkündür ve iki verininin
# ilişkisinin gücüne korelasyon denir. Korelasyon 0 ve 1 arasındadır ve 1'e yaklaştıkça ilişki güçlenir.
# Python'da korelasyon hesaplamak için np.corrcoef(x, y)[0, 1] fonksiyonu kullanılır. Ayrıca korelasyon hesaplamak
# için 3'den fazla gözlem yapmamız gerekir çünkü küçük gözlem verisinin korelasyonlu olması çok olası olabilir. 
'''
vals = []
for n in range(1000):
    x = np.arange(1, 101)
    y = x + np.random.normal(0, 5, size=100) # x ve y tamamen aynı olmasın diye y'ye küçük gürültü ekliyoruz.
    cor_xy = np.corrcoef(x, y)[0, 1]
    vals.append(cor_xy) 

print(f"Correlation: {abs(np.mean(vals))}")
'''
# Yeni gözlemlere göre var olan olasılıklarını güncelleyen sistemlere bias denir. Bias'lar yeni bilgiye göre kendini
# güncelleyen koşullu olasılıklardır. Koşullu olasılıklar ise bir olasılığın başka bir olasılığa bağlı olmasıdır.
'''
true_p = 0.5

belief = np.random.rand()
input(belief)
learning_rate = 0.1

for i in range(10000):
    flip = np.random.rand() < true_p

    learning_rate = 1 / (i + 10)

    belief = belief + learning_rate * (flip - belief)

    print(f"Flip: {flip} | Belief: {belief:.3f}")
'''
