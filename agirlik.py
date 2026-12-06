from collections import Counter
from belgeler import BELGELER
from olcum import BM25, bolum_parcala, degerlendir, gomucu, kok5, sirala

parcalar = bolum_parcala(BELGELER)
model = gomucu()
bm = BM25(parcalar, kok5)
P = model.encode(parcalar, normalize_embeddings=True)

def agirlikli_rrf(soru, w_bm25, k=60):
    q = model.encode([soru], normalize_embeddings=True)[0]
    toplam = Counter()
    for agirlik, sira in ((w_bm25, sirala(bm.skorla(soru))), (1.0, sirala(list(P @ q)))):
        for r, i in enumerate(sira):
            toplam[i] += agirlik / (k + r + 1)
    return [i for i, _ in toplam.most_common()]

for w in (1.0, 0.7, 0.5, 0.3):
    h1, h3, mrr, _ = degerlendir(parcalar, lambda s: agirlikli_rrf(s, w))
    print(f"BM25 ağırlığı {w:.1f}: hit@1={h1:.2f} hit@3={h3:.2f} MRR={mrr:.2f}")
