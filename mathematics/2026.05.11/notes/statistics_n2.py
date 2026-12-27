import matplotlib.pyplot as plt
import numpy as np
import statistics as st

# Verilerin ortalamasına mean denir ve python'da statistics kütüphanesinin .mean(data) fonksiyonu kullanılarak yada
# klasik matematikle veri / veri sayısı formülüyle bulunabilir. Verinin tam ortasındaki sayıysa ise median denir ve 
# yine statistics kütüphanesinin .median(data) fonksiyonuyla bulunabilir. Ayrıca verideki en sık tekrar eden değere
# mode denir ve statistics kütüphanesinin .mode(data) fonksiyonuyla bulunabilir. Ancak bir veri birden fazla mode'a
# sahip olabilir ama .mode fonksiyonu sadece mode'lardan birini döndürür, tüm mode'ları almak için .multimode(data)
# fonksiyonu kullanılabilir.
'''
data = np.random.randint(0, 10, 10)
mean = st.mean(data)
median = st.median(data)
mode = st.mode(data)
print(f"Data: {data}")
print(f"Mean: {mean}", f"Median: {median}", f"Mode: {mode}", sep=" | ")
'''
# Normal datalardan bahsetmiştik, normal dataların mean, median ve mode'una baktığımızda görürüz ki
# normal dağılımlı verilen mean, median ve mode'ları aynı sayılardır. Tabii ki bilgisayar çok kesin 
# hesaplama yaptığı ve ondalıklı sayılar çıktığı için mode aynı çıkmayacaktır çünkü mode en çok tekrar eden
# tam sayıdır. Bunu çözmek için normal dağılımlı datamızı yuvarlıyoruz.
'''
n_data = np.random.normal(loc=50, scale=10, size=1000)
rounded_n_data = np.round(n_data)
mean = st.mean(rounded_n_data)
median = st.median(rounded_n_data)
mode = st.mode(rounded_n_data)
print(f"Data: {rounded_n_data[:10]} •••")
print(f"Mean: {mean}", f"Median: {median}", f"Mode: {mode}", sep=" | ")
'''
# Popülasyonlar gerçek dünyadaki doğru veridir, biz ise popülasyonları bilemeyiz. Popülasyonun mean ve sigma'sını
# ölçümler yaparak ve bunları işleyerek tahmin etmeye çalışırız. Ölçüm ne kadar çok olursa, tahminlerimiz o kadar
# gerçeğe yaklaşır. Bunu python'da göstermek için önce gerçek dünyayı yani popülasyonu temsil eden bir veri oluşturuyoruz
# ve o verinin belli bir kısmını ölçtüğümüzü kabul edip, ölçtüğümüz kısmı istatistiksel olarak işliyoruz. Gördüğümüz şey
# ölçüm sayısı arttıkça mean ve sigma tahminlerimizin gerçeğe yaklaşacağıdır.
'''
true_mean = 100 # Gerçek ortalama.
true_sigma = 15 # Gerçek sapma.
population = np.random.normal(true_mean, true_sigma, 100000) # Gerçek hayattaki veri (bilmiyoruz normalde).
n = 0
errors = []
errors_2 = []
for a in range(1000): # Hatanın düşüşünü gösteren simülasyon döngüsü.
    n += 1
    sample = np.random.choice(population, size=n, replace=False)
    sample_mean = np.mean(sample)
    sample_sigma = np.std(sample, ddof=1)
    error_2 = abs(true_sigma - sample_sigma)
    error = abs(true_mean - sample_mean)
    errors_2.append(error_2)
    errors.append(error)
    print(f"True Mean: {true_mean} | Sample Mean: {sample_mean} | Error: {error}")
    print(f"True Sigma: {true_sigma} | Sample sigma: {sample_sigma} | Error: {error_2}")
plt.axhline(y=0, color="red", linestyle="--", label="0") # 0 referansı.
plt.plot(errors_2, color="green")
plt.plot(errors, color="blue") # Hata grafiği.
plt.show()
'''
# Gerçek verimiz yani popülasyonumuz normal dağılım göstermese bile o veriden yeterince 
# örneğin alınıp ortalamalarını kullanarak yaptığımız dağılım normaldir. Buna Central Limit Theorem denir.

population = np.random.exponential(scale=2, size=10000)

sample_means = []
for _ in range(1000):
    sample = np.random.choice(population, size=30)
    sample_means.append(np.mean(sample))
plt.hist(sample_means, color="blue")
plt.show()
plt.hist(population, color="red")
plt.show()
