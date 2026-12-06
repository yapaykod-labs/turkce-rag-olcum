# Türkçe RAG arama ölçümü (YapayKod Labs #001)

Türkçe şirket içi belgelerde dört arama yönteminin ve dokuz parçalama ayarının 30 soruyla karşılaştırması. Ölçümlerin anlatımı ve yorumları YapayKod'daki makalede:
https://yapaykod.com/t/77

Bu depo, makaledeki her sayıyı kendi bilgisayarında yeniden üretebilmen için var.

## Sonuçlar (bölüm bazlı parçalama, 30 parça, 30 soru)

| Yöntem | hit@1 | hit@3 | MRR@10 |
|---|---|---|---|
| BM25 (ham kelime) | 0,60 | 0,70 | 0,67 |
| BM25 (ilk 5 harf kökleme) | 0,73 | 0,83 | 0,79 |
| Embedding (LaBSE) | 0,87 | 0,93 | 0,91 |
| Hibrit (RRF, k=60) | 0,87 | 0,93 | 0,90 |

Soru bazında ham sonuçlar (her yöntemde doğru parçanın kaçıncı sırada geldiği): `sonuclar/ham_sonuclar.csv` ve `sonuclar/ham_sonuclar.json`.

## Veri

- `belgeler/`: Pusula Yazılım adında **hayali** bir şirketin altı iç belgesi (yıllık izin, masraf, uzaktan çalışma ve VPN, bilgi güvenliği, işe başlama, donanım talepleri), toplam yaklaşık 1.110 kelime. Belgeler bu deney için yazıldı; gerçek bir şirkete ait değil, içindeki kurallar ve rakamlar kurgudur.
- `sorular.csv`: 30 test sorusu, her sorunun doğru cevabını içeren ayırt edici ifade ve ifadenin geçtiği belge. Getirilen parça bu ifadeyi içeriyorsa arama başarılı sayılır. Her ifade belgelerin yalnızca birinde geçer.
- Aynı veri `belgeler.py` içinde de var; betikler oradan okur.

## Çalıştırma

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python olcum.py -v        # dört yöntem, kaybedilen sorular
python parca_olcum.py     # dokuz parçalama ayarı
python adil_olcum.py      # başlık etkisi + rank_bm25 karşılaştırması
python agirlik.py         # BM25 ağırlığı düşürülmüş hibrit
python ornek.py           # üç sorunun ilk iki sonucu
python prompt_kur.py      # prompt şablonu çıktısı
python ham_sonuclar.py    # sonuclar/ham_sonuclar.{csv,json}
```

İlk çalıştırmada LaBSE modeli Hugging Face'ten indirilir (yaklaşık 1,9 GB). Model sürümü `olcum.py` içinde `836121a0533e5664b21c7aacc5d22951f2b8b25b` revizyonuna sabitlendi. Bütün kodlar CPU'da çalışır, ekran kartı gerekmez.

`sonuclar/` klasöründeki `.txt` dosyaları bu komutların bizim çalıştırmamızdaki çıktıları; kendi çıktınla karşılaştırabilirsin.

## Ölçüm ortamı

- Python 3.12.10, Windows 11
- sentence-transformers 6.3.0, transformers 5.26.0, torch 2.6.0, numpy 2.4.3, rank-bm25 0.2.2
- AMD Ryzen 9 7950X, 32 GB RAM; embedding hesapları CPU'da yapıldı

Sonuçlar isabet ölçümü olduğu için donanıma bağlı değil. Farklı bir işletim sistemi ya da torch sürümünde kayan nokta farkları, eşit puanlı parçaların sırasını nadiren değiştirebilir.

## Sınırlar

- 30 soru küçük bir set: bir soru 0,033 puan demek. 0,93 ile 0,97 arasındaki fark tek bir soru; bu büyüklükteki farkları kesin sonuç gibi okuma.
- Soruları ve belgeleri aynı kişi yazdı. Gerçek kullanıcı soruları genelde daha dağınıktır.
- Belgeler kısa ve düzgün başlıklı. PDF'ten çıkarılmış, tablolu ya da çok uzun belgelerde sonuçlar değişir.
- Yalnızca arama aşaması ölçüldü; bir dil modelinin bulunan parçalarla doğru cevap üretip üretmediği ölçülmedi.
- LaBSE arama için eğitilmiş bir model değil. multilingual-e5 ve bge-m3 gibi modellerle karşılaştırma ayrı bir çalışmanın konusu.

## Lisans

Kod ve veri MIT lisansı ile paylaşılıyor (`LICENSE`). Kaynak gösterirsen seviniriz.
