"""Her soru ve her yöntem için doğru parçanın sırasını sonuclar/ klasörüne JSON ve CSV olarak yazar."""
import csv
import json
import os
import platform
import importlib.metadata as md

from belgeler import BELGELER, SORULAR
from olcum import bolum_parcala, gomucu, yontemler

parcalar = bolum_parcala(BELGELER)
y = yontemler(parcalar, gomucu())
satirlar = []
for soru, ifade in SORULAR:
    dogru = next(i for i, p in enumerate(parcalar) if ifade in p)
    kayit = {"soru": soru, "beklenen_ifade": ifade, "dogru_parca": parcalar[dogru].split("\n")[0]}
    for ad, fn in y.items():
        sira = fn(soru)
        kayit[ad] = sira.index(dogru) + 1
    satirlar.append(kayit)

ortam = {"python": platform.python_version(), "isletim_sistemi": f"{platform.system()} {platform.release()}",
         "paketler": {p: md.version(p) for p in ("sentence-transformers", "transformers", "torch", "numpy", "rank-bm25")},
         "model": "sentence-transformers/LaBSE@836121a0533e5664b21c7aacc5d22951f2b8b25b", "cihaz": "cpu"}
os.makedirs("sonuclar", exist_ok=True)
with open("sonuclar/ham_sonuclar.json", "w", encoding="utf-8") as f:
    json.dump({"ortam": ortam, "parca_sayisi": len(parcalar), "sorular": satirlar}, f, ensure_ascii=False, indent=1)
with open("sonuclar/ham_sonuclar.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()))
    w.writeheader()
    w.writerows(satirlar)
for ad in y:
    s = [k[ad] for k in satirlar]
    print(f"{ad:<20} hit@1 {sum(r == 1 for r in s) / 30:.2f}  hit@3 {sum(r <= 3 for r in s) / 30:.2f}  "
          f"MRR@10 {sum(1 / r for r in s if r <= 10) / 30:.2f}")
