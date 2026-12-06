import math
import re
import sys
from collections import Counter

from belgeler import BELGELER, SORULAR


def tr_kucuk(metin):
    metin = metin.replace("I", "ı").replace("İ", "i").lower()
    return metin.translate(str.maketrans("âîû", "aiu"))


def kelimeler(metin):
    return re.findall(r"[0-9a-zçğıöşü]+", tr_kucuk(metin))


def kok5(metin):
    return [k[:5] for k in kelimeler(metin)]


class BM25:
    def __init__(self, belgeler, ayirici, k1=1.5, b=0.75):
        self.ayirici = ayirici
        self.k1, self.b = k1, b
        self.tf = [Counter(ayirici(d)) for d in belgeler]
        self.uzunluk = [sum(c.values()) for c in self.tf]
        self.ort = sum(self.uzunluk) / len(self.uzunluk)
        df = Counter()
        for c in self.tf:
            df.update(c.keys())
        n = len(belgeler)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def skorla(self, sorgu):
        terimler = self.ayirici(sorgu)
        sonuc = []
        for tf, L in zip(self.tf, self.uzunluk):
            s = 0.0
            for t in terimler:
                if t in tf:
                    f = tf[t]
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * L / self.ort))
            sonuc.append(s)
        return sonuc


def bolum_parcala(belgeler):
    parcalar = []
    for ad, metin in belgeler.items():
        baslik = metin.splitlines()[0].lstrip("# ")
        for blok in re.split(r"\n(?=## )", metin):
            if blok.startswith("## "):
                parcalar.append(f"{baslik} / {blok[3:].strip()}")
    return parcalar


def pencere_parcala(belgeler, boyut, ortusme):
    if boyut <= 0:
        raise ValueError("boyut pozitif olmalı")
    if not 0 <= ortusme < boyut:
        raise ValueError("örtüşme 0 ile boyut-1 arasında olmalı")
    parcalar = []
    adim = boyut - ortusme
    for metin in belgeler.values():
        k = re.sub(r"^#+ ", "", metin, flags=re.M).split()
        for i in range(0, len(k), adim):
            parcalar.append(" ".join(k[i:i + boyut]))
            if i + boyut >= len(k):
                break
    return parcalar


def sirala(skorlar):
    return sorted(range(len(skorlar)), key=lambda i: -skorlar[i])


def rrf(*siralamalar, k=60):
    toplam = Counter()
    for s in siralamalar:
        for sira, idx in enumerate(s):
            toplam[idx] += 1 / (k + sira + 1)
    return [i for i, _ in toplam.most_common()]


def degerlendir(parcalar, siralama_fn):
    h1 = h3 = mrr = 0.0
    kayip = []
    for soru, ifade in SORULAR:
        s = siralama_fn(soru)
        dogru = [r for r, i in enumerate(s[:10]) if ifade in parcalar[i]]
        if dogru:
            r = dogru[0]
            mrr += 1 / (r + 1)
            h1 += r == 0
            h3 += r < 3
        if not dogru or dogru[0] >= 3:
            kayip.append(soru)
    n = len(SORULAR)
    return h1 / n, h3 / n, mrr / n, kayip


def gomucu():
    from sentence_transformers import SentenceTransformer
    # Sonuçların birebir tekrarlanabilmesi için model sürümü sabitlendi.
    return SentenceTransformer("sentence-transformers/LaBSE", device="cpu",
                               revision="836121a0533e5664b21c7aacc5d22951f2b8b25b")


def yontemler(parcalar, model):
    import numpy as np
    ham = BM25(parcalar, kelimeler)
    koklu = BM25(parcalar, kok5)
    P = model.encode(parcalar, normalize_embeddings=True)

    def yogun(soru):
        q = model.encode([soru], normalize_embeddings=True)[0]
        return sirala(list(P @ q))

    return {
        "BM25 (ham kelime)": lambda q: sirala(ham.skorla(q)),
        "BM25 (ilk 5 harf)": lambda q: sirala(koklu.skorla(q)),
        "Embedding (LaBSE)": yogun,
        "Hibrit (RRF)": lambda q: rrf(sirala(koklu.skorla(q)), yogun(q)),
    }


if __name__ == "__main__":
    model = gomucu()
    parcalar = bolum_parcala(BELGELER)
    print(f"Bölüm bazlı parça sayısı: {len(parcalar)}, soru sayısı: {len(SORULAR)}\n")
    print(f"{'Yöntem':<20}{'hit@1':>7}{'hit@3':>7}{'MRR':>7}")
    kayiplar = {}
    for ad, fn in yontemler(parcalar, model).items():
        h1, h3, m, kayip = degerlendir(parcalar, fn)
        kayiplar[ad] = kayip
        print(f"{ad:<20}{h1:>7.2f}{h3:>7.2f}{m:>7.2f}")
    if "-v" in sys.argv:
        for ad, k in kayiplar.items():
            print(f"\n{ad} ilk 3'te bulamadı:")
            for s in k:
                print("  -", s)
