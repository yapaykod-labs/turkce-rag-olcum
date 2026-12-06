from belgeler import BELGELER
from olcum import bolum_parcala, degerlendir, gomucu, pencere_parcala, yontemler

model = gomucu()
denemeler = [("Bölüm bazlı", bolum_parcala(BELGELER))]
for boyut in (25, 50, 100, 200):
    for ortusme in (0, boyut // 4):
        denemeler.append((f"{boyut} kelime, örtüşme {ortusme}",
                          pencere_parcala(BELGELER, boyut, ortusme)))

print(f"{'Parçalama':<26}{'adet':>5}{'BM25-5 h@3':>12}{'LaBSE h@3':>11}{'RRF h@3':>9}{'bağlam':>8}")
for ad, parcalar in denemeler:
    y = yontemler(parcalar, model)
    ort = sum(len(p.split()) for p in parcalar) / len(parcalar)
    baglam = round(3 * ort)  # ilk 3 parçayla modele giden yaklaşık kelime
    s = [degerlendir(parcalar, y[k])[1] for k in ("BM25 (ilk 5 harf)", "Embedding (LaBSE)", "Hibrit (RRF)")]
    print(f"{ad:<26}{len(parcalar):>5}{s[0]:>12.2f}{s[1]:>11.2f}{s[2]:>9.2f}{baglam:>8}")
