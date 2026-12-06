"""Ek ölçüm: (1) başlık etkisi ile parçalama etkisini ayırmak, (2) rank_bm25 ile kendi BM25'imizin farkı."""
import re

from belgeler import BELGELER
from olcum import BM25, bolum_parcala, degerlendir, gomucu, kok5, pencere_parcala, sirala, yontemler


def bolum_basliksiz(belgeler):
    parcalar = []
    for metin in belgeler.values():
        for blok in re.split(r"\n(?=## )", metin):
            if blok.startswith("## "):
                parcalar.append(blok.split("\n", 1)[1].strip() if "\n" in blok else "")
    return parcalar


def pencere_basliklı(belgeler, boyut, ortusme, bolum_de=False):
    """Sabit pencere; her parçanın başına belge adı (istenirse pencerenin başladığı bölümün adı) eklenir."""
    parcalar = []
    adim = boyut - ortusme
    for metin in belgeler.values():
        belge_adi = metin.splitlines()[0].lstrip("# ")
        kelime, bolum = [], []
        guncel = ""
        for satir in metin.splitlines()[1:]:
            if satir.startswith("## "):
                guncel = satir[3:].strip()
                continue
            for w in satir.split():
                kelime.append(w)
                bolum.append(guncel)
        for i in range(0, len(kelime), adim):
            onek = f"{belge_adi} / {bolum[i]}" if bolum_de else belge_adi
            parcalar.append(onek + ": " + " ".join(kelime[i:i + boyut]))
            if i + boyut >= len(kelime):
                break
    return parcalar


model = gomucu()
denemeler = [
    ("Bölüm bazlı, başlıklı", bolum_parcala(BELGELER)),
    ("Bölüm bazlı, başlıksız", bolum_basliksiz(BELGELER)),
    ("50/12 pencere, başlıksız", pencere_parcala(BELGELER, 50, 12)),
    ("50/12 pencere + belge adı", pencere_basliklı(BELGELER, 50, 12)),
    ("50/12 pencere + belge/bölüm adı", pencere_basliklı(BELGELER, 50, 12, bolum_de=True)),
]
print(f"{'Parçalama':<34}{'adet':>5}{'BM25-5 h@3':>12}{'LaBSE h@3':>11}{'RRF h@3':>9}")
for ad, parcalar in denemeler:
    y = yontemler(parcalar, model)
    s = [degerlendir(parcalar, y[k])[1] for k in ("BM25 (ilk 5 harf)", "Embedding (LaBSE)", "Hibrit (RRF)")]
    print(f"{ad:<34}{len(parcalar):>5}{s[0]:>12.2f}{s[1]:>11.2f}{s[2]:>9.2f}")

# (2) rank_bm25 karşılaştırması (aynı ayırıcı, aynı k1/b; fark sadece IDF formülü)
from rank_bm25 import BM25Okapi
parcalar = bolum_parcala(BELGELER)
bizim = BM25(parcalar, kok5, k1=1.5, b=0.75)
okapi = BM25Okapi([kok5(p) for p in parcalar], k1=1.5, b=0.75)
for ad, fn in (("kendi BM25 (log(1+...))", lambda q: sirala(bizim.skorla(q))),
               ("rank_bm25 BM25Okapi", lambda q: sirala(list(okapi.get_scores(kok5(q)))))):
    h1, h3, m, kayip = degerlendir(parcalar, fn)
    print(f"{ad:<26} hit@1 {h1:.2f}  hit@3 {h3:.2f}  MRR {m:.2f}")
import math
from collections import Counter
df = Counter(t for p in parcalar for t in set(kok5(p)))
n = len(parcalar)
neg = sorted((t for t, f in df.items() if math.log(n - f + 0.5) - math.log(f + 0.5) < 0), key=lambda t: -df[t])
print(f"rank_bm25: {len(df)} terimden {len(neg)} tanesinin ham Okapi IDF'i negatif (paket bunları epsilon*ortalama ile değiştiriyor): "
      + ", ".join(f"{t}({df[t]}/{n})" for t in neg[:6]))
import rank_bm25, importlib.metadata as md
print("rank_bm25", md.version("rank-bm25"))
