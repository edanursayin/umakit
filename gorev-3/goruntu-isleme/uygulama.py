import cv2
import numpy as np
import time

# 1. Video veya Kamera Kaynağı (İndirdiğin videonun adını buraya yaz)
cap = cv2.VideoCapture(r"C:\Users\HP\OneDrive\umakit\6077077-hd_1366_720_50fps.mp4") 

def bos(x):
    pass

# 2. HSV Ayar Penceresi ve Kaydırıcılar
cv2.namedWindow("HSV Ayarlari")
cv2.resizeWindow("HSV Ayarlari", 400, 300)
cv2.createTrackbar("H Alt", "HSV Ayarlari", 0, 179, bos)
cv2.createTrackbar("H Ust", "HSV Ayarlari", 179, 179, bos)
cv2.createTrackbar("S Alt", "HSV Ayarlari", 0, 255, bos)
cv2.createTrackbar("S Ust", "HSV Ayarlari", 255, 255, bos)
cv2.createTrackbar("V Alt", "HSV Ayarlari", 0, 255, bos)
cv2.createTrackbar("V Ust", "HSV Ayarlari", 255, 255, bos)

onceki_zaman = 0
kernel = np.ones((5, 5), np.uint8)

while True:
    ret, frame = cap.read()
    frame = cv2.resize(frame, (640, 480))
    
    # Video biterse başa sarması için (kamera kullanıyorsan burası çalışmaz)
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # FPS Hesaplama
    suanki_zaman = time.time()
    fps = 1 / (suanki_zaman - onceki_zaman) if onceki_zaman != 0 else 0
    onceki_zaman = suanki_zaman

    # BGR -> HSV Dönüşümü ve Trackbar Değerlerini Okuma
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h_alt = cv2.getTrackbarPos("H Alt", "HSV Ayarlari")
    h_ust = cv2.getTrackbarPos("H Ust", "HSV Ayarlari")
    s_alt = cv2.getTrackbarPos("S Alt", "HSV Ayarlari")
    s_ust = cv2.getTrackbarPos("S Ust", "HSV Ayarlari")
    v_alt = cv2.getTrackbarPos("V Alt", "HSV Ayarlari")
    v_ust = cv2.getTrackbarPos("V Ust", "HSV Ayarlari")

    alt_sinir = np.array([h_alt, s_alt, v_alt])
    ust_sinir = np.array([h_ust, s_ust, v_ust])

    # Maske Oluşturma ve Temizleme (Erode + Dilate)
    maske = cv2.inRange(hsv, alt_sinir, ust_sinir)
    temiz_maske = cv2.erode(maske, kernel, iterations=2)
    temiz_maske = cv2.dilate(temiz_maske, kernel, iterations=2)

    # Kontur Bulma ve Konum Tespiti
    konturlar, _ = cv2.findContours(temiz_maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    yukseklik, genislik, _ = frame.shape
    konum_metni = "Nesne yok"

    if len(konturlar) > 0:
        en_buyuk = max(konturlar, key=cv2.contourArea)
        if cv2.contourArea(en_buyuk) > 500:
            x, y, w, h = cv2.boundingRect(en_buyuk)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            merkez_x = x + w // 2
            merkez_y = y + h // 2
            cv2.circle(frame, (merkez_x, merkez_y), 5, (0, 0, 255), -1)

            if merkez_x < genislik / 3:
                konum_metni = "Konum: SOL"
            elif merkez_x <= (genislik * 2) / 3:
                konum_metni = "Konum: ORTA"
            else:
                konum_metni = "Konum: SAG"

    # Ekrana FPS ve Konum Yazdırma
    cv2.putText(frame, f"FPS: {int(fps)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(frame, konum_metni, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    # Pencereleri Gösterme
    cv2.imshow("Ana Goruntu", frame)
    cv2.imshow("Maske (Temizlenmis)", temiz_maske)

    # 'q' tuşuna basınca çıkış
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
cv2.imshow("Ham Maske", maske)
