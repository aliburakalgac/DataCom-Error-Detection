# Veri İletişimi - Hata Tespit Simülasyonu

Bu proje, soket programlama kullanarak **güvenilmez bir ağ üzerinde veri iletimini** simüle eder. Gönderilen veriler sunucu üzerinde rastgele bozulur ve alıcı tarafında bütünlük kontrolü yapılır.

## Proje Yapısı

Sistem 3 ana terminalden oluşur:

1.  **Client 1 (Gönderici):** Mesajı yazar, algoritmayı seçer (CRC, Parity vb.) ve paketleyip gönderir.
2.  **Server (Bozucu Kanal):** Ortadaki adamdır. Veriyi ya temiz iletir ya da **%50 ihtimalle bozar** (Bit Flip / Karakter Değiştirme).
3.  **Client 2 (Alıcı):** Gelen paketi açar, hash kontrolü yapar ve sonucu bildirir (**DATA CORRECT** veya **CORRUPTED**).

## Kullanılan Algoritmalar
* **CRC-32:** En güvenilir hata tespit yöntemi (zlib ile).
* **2D Parity:** Matris tabanlı (satır/sütun) kontrol.
* **Simple Parity:** Basit tek/çift bit kontrolü.

---

## Kurulum ve Çalıştırma

Projeyi çalıştırmak için **3 ayrı terminal** açın ve sırasıyla şu komutları girin:

### 1. Terminal (Alıcıyı Başlat)

python client2_receiver.py

### 2. Terminal (Sunucuyu Başlat)

python server_corruptor.py

### 3. Terminal (Göndericiyi Başlat)

python client1_sender.py

## Nasıl Test Edilir?

Gönderici terminaline bir mesaj yazın (Örn: NetworkTest).

Bir yöntem seçin (Örn: CRC için 3).

Sunucu terminaline bakın: Hata oldu mu? (ERROR INJECTED veya Clean).

Alıcı terminaline bakın: Sonuç ne? (DATA CORRECT veya DATA CORRUPTED).

## Hazırlayanlar

2110206022 Ali Burak Algaç
2110206061 Kerime Handan Parmaksız