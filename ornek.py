from belgeler import BELGELER
from olcum import bolum_parcala, gomucu, yontemler

parcalar = bolum_parcala(BELGELER)
y = yontemler(parcalar, gomucu())
for soru in ["Güvenlik anahtarımı kaybettim, kimi aramalıyım?",
             "Probasyon dönemi ne kadar sürüyor?",
             "Park cezası şirket tarafından ödenir mi?"]:
    print(f"\nSORU: {soru}")
    for ad in ("BM25 (ilk 5 harf)", "Embedding (LaBSE)", "Hibrit (RRF)"):
        ilk3 = [parcalar[i].split("\n")[0] for i in y[ad](soru)[:3]]
        print(f"  {ad:<18} -> {ilk3[0]}  | 2: {ilk3[1]}")
