# MT5-Auto-Trading-Bot-
Bu bot, MT5 platformunda belirli girdilere dayalı olarak otomatik alım-satım işlemleri gerçekleştirir.

Kısa Kullanım Rehberi

SYMBOL
İşlem yapmak istediğiniz ürünü belirtir.
Örnek: GOLD-T, XAUUSD, EURUSD

BASE_LOT
Başlangıç lot değerini ifade eder.
Kaldıraçlı piyasalarda işlem yapıyorsanız, lot değerini mevcut bakiye ve kaldıraç oranınıza uygun şekilde ve mümkünse düşük tutmanız tavsiye edilir.

THRESHOLD
Kâr ve zarar oranının belirlendiği eşik değerdir.
Fiyatın yaklaşık %1’lik bir bantta hareket edeceğini düşünüyorsanız, bu alana 0.1 gibi bir değer girilebilir.

Strateji Mantığı (Özet)

İşlemler alım ve satım yönünde aynı anda açılır.
Belirlenen THRESHOLD koşulu sağlandığında, işlemler eş zamanlı olarak kapatılır.
Kapanış sonrası, stratejiye göre kırılma yönünün tersine, 2× lot (X2) büyüklüğünde yeni pozisyonlar açılarak işlem döngüsü devam ettirilir.

Bot hâlen test aşamasındadır ve yüksek finansal risk barındırır. Gerçek hesaplarda kullanılması önerilmez.
Bu yazılımın kullanımı sonucu oluşabilecek doğrudan veya dolaylı hiçbir maddi kayıptan geliştirici sorumlu tutulamaz. Kullanıcı, tüm riskleri kendi sorumluluğunda kabul etmiş sayılır.


Disclaimer
This trading bot executes automated buy/sell orders on the MetaTrader 5 (MT5) platform based on predefined strategy inputs.

The project is currently under development and testing. Trading financial instruments involves significant risk and may result in the loss of capital.

The developer assumes no responsibility or liability for any financial losses or damages arising from the use of this software. Use at your own risk.
