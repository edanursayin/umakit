VİDEO VE GERÇEK ZAMANLILIK:
1-Bir Video Bilgisayar İçin Nedir?
Arka arkaya bir sürü hareketsiz fotoğrafın ve bunun yanında ses verilerinin matematiksel olarak(0,1) sıkıştırılmış
kod yığınıdır.Bilgisayar bizim gibi görüntü görmez tamamen 0 ve 1den oluşan sayılar okur ve bunu piksellere dönüştürür.
2-Kare(frame) ve FPS nedir?
Kare, hareketli görüntüyü oluşturacak olan durağan görüntülerden yalnızca biridir.FPS ise bu karelerin saniyede oluşma hızıdır.
Aslında burda GPU'nun kare üretebilme hızı da denebilir.
3-Bir karenin işlenmesi uzun sürerse FPS'e ne olur, FPS neden önemlidir?
Bu durum videonun kalitesini etkileyebilir mesela bir işlemcinin 30 saniyede 30 kare üretmesi ile 30 saniyede 10 kare
üretmesi arasında çok fark olur çünkü videonun netliği bozulur. Video kesintili olabilir.Video akıcı bi şekilde izlenemez.
MORFOLOJİK İŞLEMLER:
1-Erode(aşındırma) ve Dilate(genişletme)işlemleri ikili(binary) bir maske üzerinde ne yapar?
Nesne sınırlarını genişletir,nesnenin içinde veya çevresinde istenmeyen gereksiz küçük noktaları temizler, nesnenin kendi
içindeki boşlukları doldurur,ana nesnelerin dış hatlarını yumuşatır ve şekilleri geliştirir.
2-Opening ve closing nedir?
Nesne üzerinde erode ve dilate yaptığımızda nesnenin orijinal boyutu bozulabiliyor. Örneğin nesnenin sınırlarını düzenlerken
nesneyi de küçültüp büyütebiliyoruz. Ancak bu işlemlerden önce yapılan opening ve closing işlemleri sayesinde nesnenin orijinal
boyutunu koruyabiliriz.
3-Maskedeki küçük gürültü noktalarını ve delikleri temizlemek için hangisi kullanılır?
Küçük gürültü noktalarını temizlemek için opening yapıp önce erode işlemi uygulanır ve ardından dilate yaparak küçülen nesneyi
eski boyutuna döndürürüz; delikleri temizlemek içinse closing yapıp önce dilate uygulanır ve boşluklar doldurulur ardından erode
işlemi ile dışarı taşan fazlalıklar temizlenir.
KONTURLAR:
1-Kontur nedir?
Bir nesnenin sınırı boyunca aynı renk veya yoğunlukta olan noktaları birleştirip nesnenin şeklini ve dış hattını ortaya çıkaran
bir uygulamadır.
2-cv2.findContours bize ne döndürür?
OpenCvde kontur tespiti için yaygın olarak kullanılan bir fonksiyondur.Görüntüdeki tüm tespit edilen konturlerin
listesini döndürür.
3-Bir konturun alanı,sınırlayıcı kutusu (cv2.boundingRect) ve merkezi (moments) nasıl hesaplanır?
Konturu alanı için konturün üzerindeki 8x,y) koordinatları alınır ve çapraz çarpımlar ile kapalı bölgenin alanı bulunur ancak kontur
kendi kendini kesiyorsa veya bölge tamamen kapalı değilse alan '0' çıkabilir.cv2.boundingRec fonksiyonu konturu tamamen içine alan
eksenlere paralel en küçük dikdörtgeni bulur, burda bulmak için x,y,w(genişlik),h(yükseklik) koordinatlarını döndürür.
merkez hesaplama konusu ise öncelikle konturun alanı hesaplanır, piksellerin yatay (x) ve dikey(y) konumları alt alta toplanır
Daha sonra bulduğumuz toplamlar sırayla bulduğumuz alan değerine bölünür. Bu şekilde binevi ağırlık merkezini bulmuş oluruz.
KLASİK GÖRÜNTÜ İŞLEME VE MAKİNE ÖĞRENMESİ.
1-Bu görevde yazdığınız "kuralları elle belirlenmiş" yöntem ile makine öğrenmesi arasındaki temel fark nedir?
Kuralları elle belirlenmiş yöntemde insan bilgisayara bir şeyler öğretmek içi kodları tek tek eliyle yazar.Yani bilgisayara
şu şu şöyle ise bu böyledir diye nasıl sorusunu öğretiriz. Ancak makine öğrenmesinde bilgisayara verileri verirsin, bilgisayar tamamen
kendi halinde neyin ne olduğunu bulmaya çalışır.
2-Bir model "öğrenirken" aslında ne olur? Veri seti, eğitim (train) ve test ayrımı neden yapılır?
Algoritmalar kendilerine verilen girdilere dayanarak tahminler yürütmek ve kararlar almak için tasarlanan yollardır.
Aynı zamanda bir problemi çözecek davranışın komutların ya da deyimlerin adım adım ortaya konulması anlamına gelir.
Model ise bir algoritmanın bir sistemi, uygulamayı en verimli şekilde çalışacak hale getirerek belirli bir eğitim veri kümesi üzerinde
performasını iyileştirme sürecinin sonucunda ortaya çıkan malzemedir.Bir model öğrenirken veriler üzerinde tahmin yapar, ne kadar
hata yaptığını ölçer ve hatalarını azaltacak yönde kendini günceller, geliştirir.Model, eğitim veri kümesindeki genel kuralları kavrar
ve daha önce görmedğiğ verilerle de doğru tahmin yapabiliir.
3-Veri seti, eğitim (train) ve test ayrımı neden yapılır?
Veri seti eğitim veri kümesi ve doğrulama veri kümesi olarak ayrılır. Eğitim veri kümesi modelimizi eğitmek için kulllandığımız verilerin
tümüdür.Doğrulama seti ise modelin ona verilen verilerden ayrı olarak hiç görmediği verilerle ne yapabilceğini göstermek içi kullanılır
Modelin veriyi ezberlemek yerine gerçekten öğrenip öğrenmediği ölçülür.
4-Hangi durumlarda renk eşikleme yeterli olur, hangi durumlarda bir öğrenen modele ihtiyaç duyarız?
Öncelikle renk eşikleme nedir? Renk eşikleme bir görüntüde bulunan pikselleri belli bir eşik değerine göre ayırmaktır.Örneğin bir pikselin
görüntü yoğunluğu sabit eşik değerinin altıydaysa o piksel siyah, üstündeyse beyaz olarak sınıflandırılır.
Renkli görüntüler de eşiklenebilir.Burda görüntünün RGB bileşenlerinin her biri için ayrı bir eşik değeri belirlenir.Ardından bu eşikler AND
yöntemi ile birleştirilir(tüm koşulların doğruysa doğru yanlışşsa yanlış sonucunu veren mantık işlemi/ 1ve0=0 1ve1=1)
Renk eşikleme nesnenin arkaplandan bariz bir şekilde ayrıldığı, şekil analizine gerek duyulmayan durumlarda kullanılır
Karmaşık bir arkaplan, değişken ışık vs. varsa bir modele ihtiyaç duyarız.Yani gerçek dünya koşulları renk eşikleme kullanmaya pek uygun olmaz.
