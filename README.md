# 🔐 Password Controller — Parola Güçlülük Kontrol Aracı

Parolanızın ne kadar güvenli olduğunu **gerçek zamanlı** olarak analiz eden, güçlü parola önerileri sunan ve şifrelerinizi şifreli biçimde saklayan masaüstü uygulaması.

---

## 📸 Ekran Görüntüsü

> *(Buraya uygulama ekran görüntüsü ekleyebilirsiniz)*

---

## ✨ Özellikler

- 🔍 **Gerçek zamanlı analiz** — yazdıkça anında güç skoru
- 📊 **6 kriter kontrolü** — uzunluk, büyük/küçük harf, rakam, özel karakter
- 💡 **Akıllı öneriler** — eksik kriterlere göre kişisel tavsiyeler
- 💾 **Şifre kaydetme** — şifrelerinizi base64 ile şifreli dosyaya kaydedin
- 🗂 **Şifrelerim paneli** — ana şifre korumalı, gizli/göster özellikli liste
- 🖥 **Sade arayüz** — Tkinter ile hafif ve hızlı masaüstü uygulaması

---

## 🛡 Güvenlik

| Katman | Yöntem |
|---|---|
| Ana şifre | SHA-256 hash ile saklanır |
| Kayıtlı şifreler | Base64 ile kodlanır |
| Veri akışı | Hiçbir veri internete gönderilmez |

---

## 🚀 Kurulum

### Gereksinimler
- Python 3.8 veya üzeri
- Tkinter *(Python ile birlikte gelir)*

### Çalıştırma

```bash
# Repoyu klonla
git clone https://github.com/Betuel01/Password_Controller.git

# Klasöre gir
cd Password_Controller

# Uygulamayı başlat
python PCA.py
```

---

## 📦 .exe Olarak Derleme

```bash
pip install pyinstaller
pyinstaller --onefile --windowed PCA.py
```

Derleme tamamlandığında `dist/PCA.exe` dosyası oluşur.

---

## 📁 Dosya Yapısı

```
Password_Controller/
│
├── PCA.py              # Ana uygulama
├── sifrelerim.txt      # Kaydedilen şifreler (otomatik oluşur)
├── ana_sifre.hash      # Ana şifre hash'i (otomatik oluşur)
└── README.md
```

---

## 🖥 Kullanım

1. Uygulamayı başlat
2. Şifreni giriş alanına yaz — güç skoru anlık güncellenir
3. Yeşil kriterler geçildi, gri olanlar eksik demektir
4. **💾 Bu şifreyi kaydet** butonuyla şifreni kaydet
5. **🗂 Şifrelerim** butonuyla kayıtlı şifrelerine eriş *(ana şifre gerekli)*

---

## 🤝 Katkı

Pull request ve öneriler memnuniyetle karşılanır!

1. Repoyu fork'la
2. Yeni branch oluştur (`git checkout -b ozellik/yeni-ozellik`)
3. Değişikliklerini commit et (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'i push'la (`git push origin ozellik/yeni-ozellik`)
5. Pull request aç

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.

---

<p align="center">
  <b>Betuel01</b> tarafından geliştirildi
</p>
