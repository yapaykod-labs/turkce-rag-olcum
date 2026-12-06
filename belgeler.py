"""Kurgusal bir şirketin (Pusula Yazılım) iç belgeleri ve test soruları."""

BELGELER = {
    "izin.md": """# Yıllık İzin ve Mazeret İzinleri

## Yıllık izin hakkı
Pusula'da izin günleri kıdemle birlikte üç basamakta artar ve her basamak yasal asgarinin iki gün üzerindedir. Şirketteki ilk beş yılını dolduran çalışanın hakkı on altı iş günüdür. Altıncı yıldan itibaren hak yirmi iki iş gününe yükselir, on altıncı yıldan sonra ise yirmi sekiz iş gününü bulur. Elli yaşını geçenler hangi basamakta olursa olsun yirmi iki günden aşağı izin almaz.

## İzin talebi nasıl açılır
İzin talepleri İK portalındaki "Talepler" ekranından açılır. Talebini iznin ilk gününden en az iki hafta önce sisteme gir; daha kısa sürede açılan talepler yalnızca acil durumlarda değerlendirilir. Yöneticiniz talebi üç iş günü içinde onaylamazsa sistem talebi bir üst yöneticiye otomatik olarak iletir. Onaylanan izinler ekip takvimine kendiliğinden işlenir.

## Kullanılmayan izinler
Bitmeyen izinler yanmaz ama hepsi de taşınmaz: ertesi yıla en fazla on gün aktarabilirsin, fazlası 31 Aralık'ta sıfırlanır. Devreden günler Mart ayının sonuna kadar kullanılmazsa silinir. İş akdi sona erdiğinde kullanılmamış izin günlerinin ücreti son maaşla birlikte ödenir.

## Mazeret izinleri
Evlenen çalışana üç gün, çocuğu olan babaya beş gün babalık izni verilir. Birinci derece yakınını kaybeden çalışan üç gün ücretli mazeret izni kullanır. Taşınma için yılda bir kez bir günlük izin hakkı vardır. Mazeret izinleri yıllık izinden düşülmez.

## Hastalık raporu
Hastalık durumunda alınan e-rapor, sistem üzerinden otomatik olarak İK'ya düşer; ayrıca kâğıt rapor getirmeniz gerekmez. İki günü aşan raporlarda ilk iki günün ücreti şirket tarafından tamamlanır.
""",
    "masraf.md": """# Masraf İadesi Yönergesi

## Hangi harcamalar iade edilir
İş seyahatindeki ulaşım, konaklama ve yemek giderleri ile müşteri toplantısı için yapılan ikramlar iade kapsamındadır. Kişisel kullanım için alınan eşyalar, trafik cezaları ve otoparkta bırakılan aracın çekici ücreti iade edilmez.

## Günlük limitler
Yurt içi seyahatte günlük yemek limiti kişi başı 1.250 TL'dir. Konaklamada gecelik üst sınır İstanbul, Ankara ve İzmir için 4.500 TL, diğer iller için 3.200 TL'dir. Limiti aşan kısım ancak birim direktörünün yazılı onayıyla ödenir.

## Fiş ve fatura kuralları
Her harcama için şirket adına kesilmiş e-fatura ya da e-arşiv fatura gerekir. Kişi adına düzenlenmiş fişler kabul edilmez. Faturanın fotoğrafı mobil uygulamadaki "Masraf Ekle" düğmesiyle yüklenir; kâğıt asıllarının saklanmasına gerek yoktur.

## Başvuru süresi ve ödeme
Masraf formu harcama tarihinden itibaren en geç otuz gün içinde gönderilmelidir. Otuz günü geçen başvurular reddedilir. Onaylanan masraflar her ayın 15'inde ve son iş gününde maaş hesabına yatırılır.

## Kurumsal kart
Ayda 20.000 TL'nin üzerinde harcama yapan çalışanlara kurumsal kredi kartı verilir. Kurumsal kartla yapılan harcamalarda da fatura yükleme zorunludur. Kartın kaybolması hâlinde finans ekibine ve bankaya aynı gün haber verilmelidir.
""",
    "uzaktan.md": """# Uzaktan Çalışma ve VPN Kullanımı

## Kimler evden çalışabilir
Deneme süresini bitiren herkes ev günlerini kendisi seçer: iki gün evden çalışmak için kimseye sormak gerekmez, üçüncü bir ev günü ise ekip liderinin onayıyla eklenebilir. Ekip toplantıları salı günü yapıldığı için salı ev günü seçilemez. Tamamen uzaktan çalışma, yalnızca başka şehirde yaşayan ve sözleşmesinde bu madde yer alan çalışanlar için geçerlidir.

## VPN kurulumu
Şirket ağına dışarıdan bağlanmak için WireGuard tabanlı "PusulaVPN" istemcisi kullanılır. İstemci, yazılım merkezinden kurulur ve ilk açılışta kurumsal e-posta adresinizle oturum açmanızı ister. Kurulum sırasında yönetici yetkisi gerekmez.

## Bağlantı sorunları
VPN bağlanıyor ama iç sitelere erişilemiyorsa önce bilgisayarın saatinin doğru olduğunu kontrol edin; saat farkı beş dakikayı geçerse kimlik doğrulama başarısız olur. Hata kodu VPN-403 alıyorsanız hesabınız uzaktan erişim grubunda değildir; yöneticinizden yetki istemeniz gerekir. VPN-504 kodu sunucu tarafında bakım olduğunu gösterir.

## Kamusal ağlar
Kafe, havalimanı veya otel gibi ortak kablosuz ağlarda VPN açılmadan hiçbir iş uygulamasına giriş yapılmamalıdır. Mümkünse telefonunuzun mobil erişim noktası tercih edilmelidir.

## Ev ofis desteği
Uzaktan çalışan personele yılda bir kez 6.000 TL'ye kadar ergonomik sandalye ya da monitör desteği verilir. İnternet faturası için aylık 400 TL katkı payı maaşa eklenir.
""",
    "guvenlik.md": """# Bilgi Güvenliği Kuralları

## Parola kuralları
Kurumsal hesap parolaları en az on altı karakter olmalıdır. Parolalar düzenli aralıklarla zorla değiştirilmez; yalnızca sızıntı şüphesi olduğunda değiştirilir. Aynı parolanın başka bir sitede kullanılması yasaktır. Şirket, tüm çalışanlara ücretsiz parola yöneticisi lisansı sağlar.

## İki adımlı doğrulama
E-posta, kod deposu ve İK portalı için iki adımlı doğrulama zorunludur. SMS yerine doğrulayıcı uygulama ya da donanım anahtarı kullanılmalıdır. Donanım anahtarı kaybolursa BT destek hattına 4357 dahili numarasından ulaşılır.

## Oltalama e-postaları
Şüpheli bir e-posta aldığınızda bağlantıya tıklamayın ve ekleri açmayın. E-posta istemcisindeki "Oltalama Bildir" düğmesine basmanız yeterlidir; bildirim güvenlik ekibine iletilir. Yanlışlıkla bağlantıya tıkladıysanız bilgisayarı ağdan ayırıp hemen güvenlik ekibini arayın.

## Veri sınıflandırma
Belgeler dört sınıfa ayrılır: Genel, İç, Gizli ve Çok Gizli. Gizli ve Çok Gizli belgeler şirket dışındaki bulut depolama servislerine yüklenemez. Müşteri kişisel verileri her zaman Gizli sınıfındadır.

## Cihaz kaybı
Şirket dizüstü bilgisayarı ya da telefonu kaybolursa veya çalınırsa en geç iki saat içinde BT'ye bildirilmelidir. Cihaz uzaktan kilitlenir ve diski silinir. Disk şifrelemesi tüm dizüstü bilgisayarlarda zorunludur.
""",
    "ise-baslama.md": """# İşe Başlama Rehberi

## İlk gün
İlk gün saat 09.30'da resepsiyonda karşılanırsınız. Yanınızda kimlik kartınızın ve banka IBAN bilginizin olması yeterlidir. Kartınız ve bilgisayarınız ilk gün öğleden önce teslim edilir.

## Deneme süresi
Deneme süresi iki aydır. Bu süre içinde size bir "yol arkadaşı" atanır; ilk haftanızdaki sorular için önce ona başvurun. Deneme süresinin sonunda yöneticinizle bir değerlendirme görüşmesi yapılır.

## Zorunlu eğitimler
KVKK ve siber güvenlik modülleri öğrenme platformunda seni bekliyor; işe girişinin ilk ayı dolmadan ikisini de bitirmiş olman gerekiyor. Eğitimler öğrenme platformunda çevrim içi olarak verilir ve toplam yaklaşık üç saat sürer. Tamamlanmayan eğitimler deneme süresi değerlendirmesinde dikkate alınır.

## Yan haklar
Yemek kartına her ay 5.500 TL yüklenir. Özel sağlık sigortası işe başladığınız ayın sonunda başlar ve eşinizi ile çocuklarınızı da kapsayacak biçimde genişletilebilir. Spor salonu üyeliği için yıllık destek tutarı 7.000 TL'dir.

## Çalışma saatleri
Güne 08.00 ile 10.30 arasında istediğin saatte başlayabilirsin. Toplantılar yalnızca 11.00 ile 15.00 arasındaki ortak zaman diliminde konur; bu aralıkta ulaşılabilir olman yeterli. Haftalık çalışma süresi kırk beş saattir.
""",
    "donanim.md": """# Donanım ve Yazılım Talepleri

## Standart ekipman
Yazılım geliştiricilere 32 GB bellekli dizüstü bilgisayar, diğer çalışanlara 16 GB bellekli model verilir. Her çalışana bir harici monitör, klavye ve fare seti sağlanır. Cihazlar üç yılda bir yenilenir.

## Ek donanım talebi
İkinci monitör, docking istasyonu ya da kulaklık gibi ek talepler BT portalında "Donanım Talebi" formuyla yapılır. Talepler yönetici onayından sonra ortalama beş iş günü içinde teslim edilir. Stokta olmayan ürünlerde bu süre üç haftayı bulabilir.

## Yazılım lisansları
Ücretli bir yazılım ihtiyacı için önce yazılım merkezinde onaylı bir alternatif olup olmadığına bakılmalıdır. Onaylı listede olmayan yazılımlar için güvenlik ekibinin incelemesi gerekir ve bu inceleme yaklaşık on gün sürer. Kişisel lisansla şirket cihazına yazılım kurulmaz.

## Arıza ve onarım
Arızalı cihazlar için BT destek kaydı açılır. Onarım süresince size yedek bir dizüstü bilgisayar verilir. Sıvı teması gibi kullanıcı kaynaklı hasarlarda onarım ücreti ilk seferde şirket tarafından karşılanır.

## Cihaz iadesi
İşten ayrılırken tüm cihazlar son çalışma gününde BT'ye teslim edilir. Teslim edilmeyen cihazların bedeli bordrodan kesilir.
""",
}

# (soru, cevabın geçtiği ayırt edici ifade)
SORULAR = [
    ("Kullanmadığım izin günleri seneye aktarılıyor mu?", "en fazla on gün aktarabilirsin"),
    ("Kaç yıl çalışınca yıllık izin yirmi iki güne çıkıyor?", "yirmi iki iş gününe yükselir"),
    ("Yöneticim izin talebimi onaylamazsa ne olur?", "bir üst yöneticiye otomatik"),
    ("Babalık izni kaç gün?", "beş gün babalık"),
    ("Ev değiştirirken izin alabilir miyim?", "Taşınma için"),
    ("Doktordan aldığım raporu İK'ya götürmem gerekiyor mu?", "kâğıt rapor getirmeniz gerekmez"),
    ("Ankara'da otelde kalırsam en fazla ne kadar ödenir?", "4.500 TL"),
    ("Park cezası şirket tarafından ödenir mi?", "trafik cezaları"),
    ("Fişi kendi adıma aldırırsam kabul edilir mi?", "Kişi adına düzenlenmiş fişler"),
    ("Masrafımı kaç gün içinde bildirmeliyim?", "en geç otuz gün içinde"),
    ("Masraf ödemeleri hangi günlerde yatıyor?", "her ayın 15'inde"),
    ("Kurumsal kredi kartını kimler alabiliyor?", "20.000 TL"),
    ("Haftanın kaç günü evden çalışabilirim?", "iki gün evden çalışmak"),
    ("VPN-403 hatası ne demek?", "uzaktan erişim grubunda değildir"),
    ("VPN bağlanıyor ama iç sayfalar açılmıyor, ne yapmalıyım?", "saatinin doğru olduğunu"),
    ("Havalimanı wifi'ına bağlanırken nelere dikkat etmeliyim?", "VPN açılmadan"),
    ("Evden çalışanlara masa sandalye desteği var mı?", "6.000 TL"),
    ("Şifremi her üç ayda bir değiştirmem gerekiyor mu?", "zorla değiştirilmez"),
    ("Parolam en az kaç karakter olmalı?", "on altı karakter"),
    ("Güvenlik anahtarımı kaybettim, kimi aramalıyım?", "4357"),
    ("Sahte olduğunu düşündüğüm bir maili nasıl raporlarım?", "Oltalama Bildir"),
    ("Müşteri verilerini Google Drive'a yükleyebilir miyim?", "bulut depolama servislerine yüklenemez"),
    ("Laptopum çalındı, ne kadar sürede haber vermeliyim?", "iki saat içinde"),
    ("İlk iş günümde yanımda ne getirmeliyim?", "IBAN"),
    ("Probasyon dönemi ne kadar sürüyor?", "Deneme süresi iki aydır"),
    ("KVKK eğitimini ne zamana kadar bitirmeliyim?", "ilk ayı dolmadan"),
    ("Yemek kartına ayda ne kadar para yükleniyor?", "5.500 TL"),
    ("Mesai saatleri esnek mi?", "istediğin saatte başlayabilirsin"),
    ("İkinci ekran istiyorum, nereden talep ederim?", "Donanım Talebi"),
    ("Bilgisayarıma kahve döktüm, tamir parasını ben mi öderim?", "ilk seferde şirket"),
]
