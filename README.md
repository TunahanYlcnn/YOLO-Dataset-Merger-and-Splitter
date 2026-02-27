# 🛠️ YOLO Veri Seti Birleştirici ve Bölücü

Bu araç, farklı kaynaklardan gelen ve `.zip` formatında saklanan nesne algılama (YOLO) veri setlerini tek bir ana veri setinde birleştirmek için tasarlanmıştır. Verileri otomatik olarak temizler, eşleştirir ve eğitim süreci için hazır hale getirir.



## ✨ Özellikler
* **Toplu Zip İşleme:** Belirlenen klasördeki tüm zip dosyalarını otomatik olarak açar.
* **Görsel-Etiket Doğrulama:** Sadece etiketi bulunan görselleri işleme alarak veri kalitesini korur.
* **Otomatik Bölme:** Veriyi %80 Train, %10 Validation ve %10 Test oranında rastgele dağıtır.
* **Sıralı İsimlendirme:** Tüm dosyaları `split_00001` formatında yeniden isimlendirerek dosya adı çakışmalarını önler.

## 🛠️ Kurulum
Projenin çalışması için gerekli kütüphaneleri yükleyin:
```bash
pip install scikit-learn