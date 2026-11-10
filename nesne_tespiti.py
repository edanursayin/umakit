import cv2

# Haar Cascade model yolunu OpenCV içinden alıyoruz
try:
    cascade_yolu = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    yuz_cascade = cv2.CascadeClassifier(cascade_yolu)
except AttributeError:
    print("HATA: OpenCV henüz tam yüklenemedi veya dosya adı çakışması var.")
    exit()

if yuz_cascade.empty():
    print("HATA: Model dosyası yüklenemedi!")
    exit()

cap = cv2.VideoCapture(0)
print("Yapay Zeka Kamerası Başlatıldı! Çıkmak için 'q' tuşuna bas...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera görüntüsü alınamadı!")
        break

    gri = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    nesneler = yuz_cascade.detectMultiScale(gri, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in nesneler:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "ENGEL DETECTED", (x, y - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    cv2.imshow("Otonom Arac - Yapay Zeka Nesne Tespiti", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
