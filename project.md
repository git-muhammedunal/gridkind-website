# Gridkind web sitesi: proje belgesi

Gridkind iOS oyununun (ayrı repo: `../gridkind`) tanıtım, nasıl oynanır, destek ve gizlilik sayfaları. GitHub Pages ile
yayınlanır. Floelings sitesinden (`../floelings-website`) uyarlandı: aynı tek betikli üretim, aynı iki dil düzeni, oyunun kendi
görünümü. Bu belge siteyi sıfırdan bugünkü haline getirecek kadar eksiksiz tutulur; her değişiklik aynı turda buraya işlenir.

> **Son güncelleme:** 17 Aralık 2026 (site kuruldu; ekran görüntüsü yuvaları boş, App Store görselleri hazırlanınca dolacak).

## Yayın

- Repo (kurulacak): `https://github.com/git-muhammedunal/gridkind-website` (**public**; ücretsiz hesapta Pages yalnız public
  repodan yayınlanır, oyunun kodu kendi reposunda kalır). Yerel klasörde `git init` yapıldı; ilk commit ve push kullanıcıda.
- Pages ayarı (kullanıcı yapar): Settings → Pages → Source "Deploy from a branch" → `main` / `/ (root)`.
- Adresler (App Store Connect'te İngilizce yerelleştirmeye İngilizce, Türkçeye Türkçe adres girilir):

| Ne | İngilizce | Türkçe |
|---|---|---|
| Ana sayfa (Marketing URL) | `https://git-muhammedunal.github.io/gridkind-website/` | `…/gridkind-website/tr/` |
| Destek (Support URL) | `…/support.html` | `…/tr/support.html` |
| Gizlilik (Privacy Policy URL) | `…/privacy.html` | `…/tr/privacy.html` |
| Nasıl oynanır | `…/guide.html` | `…/tr/guide.html` |

- `.nojekyll`: Jekyll kapalı, dosyalar olduğu gibi sunulur. `.gitignore`: `.DS_Store`.
- Önbellek: Pages `max-age=600` verir. `style.css` ve `site.js` bağlantılarında ortak sürüm eki var (`?v=1`); biri değişince
  `tools/build.py`'deki `CSS_VERSION` bir artırılır ve betik çalıştırılır. Tarayıcıda eski görünürse ⌘⇧R.
- Derleme sunucusu yok; düz HTML + tek CSS + tek JS.

## Üretim (`tools/build.py`)

Sekiz HTML dosyası ve `assets/grain.svg` tek betikten üretilir; **HTML elle düzenlenmez**:

```sh
python3 -I tools/build.py                       # varsayılan kaynak ../gridkind/docs/16-gizlilik.md
python3 -I tools/build.py <yol>/16-gizlilik.md  # başka yerdeki kaynakla
```

- Sayfa metinleri betikteki `INDEX`, `GUIDE`, `SUPPORT` sözlüklerinde (her biri `en` ve `tr`); teknikler `TECHNIQUES`,
  seviye adları `LEVELS`; ortak üst çubuk ve alt bilgi `page()` işlevinde, arayüz sözcükleri `UI`'da.
- **Gizlilik metni** elle yazılmaz: oyun reposundaki `docs/16-gizlilik.md`'nin §16.1 (Türkçe) ve §16.2 (İngilizce) alıntı
  bloklarından birebir alınır (Floelings ile aynı ayrıştırıcı): ilk satırdan başlık ve tarih, `**N. Başlık.**` → `<h2>`, `• ` →
  liste, satır ortasındaki ` • ` öncesi paragraf sonrası liste, boş satır → paragraf sonu, art arda satırlar → `<br>`, `**…**` →
  `<strong>`, `https://…` → bağlantı, e-posta → `mailto:`. Oyunda gizlilik metni değişince betik yeniden çalıştırılır.
- **Metinlerin kaynağı:** tanıtım metinleri oyunun mağaza metninden (§17.3, §17.4), kurallar §2, §10, satın alma ve reklam §15'ten,
  destek soruları ayarlar sayfası (§7.8) düğme adlarıyla (Restore Purchases / Satın alımları geri yükle, Privacy choices /
  Gizlilik seçenekleri, Daily reminder / Günlük hatırlatma, Contact us / Bize yaz). Oyunda bunlar değişince betikteki metin elle
  güncellenir. Teknik adları `CoachTemplates.techniqueName`, seviyeleri `Technique.level` ile aynı.
- **İpucu demosu:** bulmaca `PUZZLE` (81 karakter). Betikteki küçük çözücü tek çözümü doğrular, en çok boş hücreli kutudaki
  "gizli tek" adımını (tek aday olmayan) bulur ve çözümle karşılaştırır; uymazsa betik durur. Bugünkü bulmacada adım: 3. kutu,
  satır 3 sütun 7, rakam 5. Koçun üç cümlesi (`coach_lines`) `Sudoku/Coach/CoachTemplates.swift`'teki gizli tek şablonlarıyla
  birebir ("Look at box 3. One digit has only one place left to go here." → "Hidden Single: in box 3, the marked cell is the only
  place for 5." → "Answer: 5 goes in the marked cell."; Türkçesi "3. kutuya bak. …", "Gizli tek: 3. kutuda 5 rakamının girebileceği
  tek yer işaretli hücre.", "Cevap: işaretli hücreye 5 yerleşti."). Şablon değişirse `coach_lines` da değişir.
- Her sayfada `hreflang` (en, tr, x-default); mutlak adres tabanı `BASE`.

## Dosya yapısı

```
index.html, guide.html, support.html, privacy.html              İngilizce (üretilir)
tr/index.html, tr/guide.html, tr/support.html, tr/privacy.html  Türkçe (üretilir)
assets/style.css            ortak stil (elle yazılır)
assets/site.js              belirme ve ipucu demosu (elle yazılır)
assets/grain.svg            masa dokusu (üretilir)
assets/screens/             App Store ekran görüntüleri (şimdilik boş, .gitkeep)
assets/logo.png             512 px, oyunun AppIcon.png'sinden (sips)
assets/apple-touch-icon.png 180 px, aynı kaynaktan
assets/favicon.png          64 px, aynı kaynaktan
tools/build.py              site üretici
.nojekyll, .gitignore, README.md, project.md
```

## İçerik

- **İletişim:** `muhammedunal.dev@gmail.com` (oyunun destek adresi, oyun §16.0).
- **Ana sayfa:** sekme "Gridkind: Sudoku Coach" / "Gridkind: Sudoku Koçu". Sırayla:
  1. Giriş: oyunun logosu (Zeki + U D O K U), altında büyük "Gridkind" adı, "Sudoku with a coach that teaches, not tells." /
     "Cevabı söylemeyen, öğreten bir koçla sudoku.", krem büyük "Coming soon to the App Store" / "Yakında App Store'da" (tıklanmaz,
     `disabled`; App Store kimliği alınınca bağlantı olur) ve ahşap "How to play" düğmesi.
  2. İpucu demosu: "Shows the way, not the answer" / "Cevabı değil yolu gösterir" başlığı, açıklama, solda tahta, sağda koç kartı
     (Zeki, turuncu "COACH/KOÇ" rozeti, üç basamak çipi "Where to look · Which technique · The answer" / "Nereye bak · Hangi teknik ·
     Cevap", koçun sözü, hardal "Hint/İpucu" düğmesi, son basamakta "Again/Yeniden"). Boştaki söz: "Stuck? Tap Hint. I'll show you
     where to look first." / "Takıldın mı? İpucu'na dokun. Önce nereye bakacağını göstereyim."
  3. "A look inside" / "Oyundan görüntüler": beş ekran görüntüsü yuvası (aşağıda), altında başlıkları.
  4. Altı özellik levhası: No penalties, Ask why, A coach that knows you, Honest puzzles, A new puzzle every day, On your device
     offline (Türkçeleri betikte).
  5. Ücretsiz ve Tam sürüm levhaları (yeşil ve hardal onay işaretli listeler; tam sürüm levhası açık hardal `#FFF4D6`, kalınlık
     `#D9B462`), altında reklam notu. Fiyat yazılmaz (ülkeye göre değişir).
  6. Gereksinimler (iOS/iPadOS 26, iki dil) ve "New to sudoku?" bağlantı levhası (ahşap How to play düğmesi).
- **Ekran görüntüleri:** şimdilik boş (kullanıcı kararı, 17 Ara 2026: App Store görselleri hazırlanınca yüklenecek). Yuvalar
  kesikli kenarlı boş telefon oranlı çerçeve (1290:2796, köşe 22, 168 px genişlik), üstte "Screenshots arrive with the App Store
  release." / "Ekran görüntüleri App Store'a çıkışla birlikte gelecek." notu. Başlıklar oyunun §17.5 sırası: Shows the way, not the
  answer · Ask why a 5 can't go here · A coach that knows you · A new puzzle every day · No penalties, no ads in play (Türkçe:
  Cevabı değil yolu gösterir · Neden 5 olamaz? Sor. · Seni tanıyan koç · Her gün yeni bulmaca · Ceza yok, oyunda reklam yok).
  **Doldurmak için:** görseller `assets/screens/` altına konur (ör. `en-01.png`, `tr-01.png`), `build.py`'deki `SCREENS`
  listelerinde ilgili `None` dosya adıyla değiştirilir, betik çalıştırılır; görsel gelen yuvada çerçeve yerine resim çıkar, hepsi
  dolunca not kalkar. Görsel boyutu farklıysa `screens()` içindeki `width`/`height` ve CSS `aspect-ratio` güncellenir.
- **Nasıl oynanır:** oyunda ayrı bir "How to play" ekranı olmadığı için kurallar ve oyun davranışından yazıldı. On numaralı levha
  (The rules, Placing digits, Notes, Mistakes, Hints in three steps, Ask "Why?", Technique map and For you, Master mode, Daily puzzle,
  On iPad), numara kareleri seviye renklerinde sırayla; ardından "The twelve techniques" levhası: seviye rozeti (Easy … Master,
  seviye renginde) ve her teknik için tek cümle (Kolay/Orta açıklamaları koçun teknik tanımlarından).
- **Destek:** e-posta kutusu ("Ayarlar → Bize yaz" de anılır) + 13 soru (ücretsiz mi, tam sürüm, reklam nerede, geri yükleme, hata,
  ipucu, internet, cihazlar, sıralama, iCloud eşitleme, günlük hatırlatma, reklam tercihleri, veri silme).

## Görünüm

Oyunun masa oyunu sahnesi (oyun §6); tek görünüm, açık/koyu ayrımı yok. Renkler oyunun `Theme`'inden.

- **Zemin:** masa `#22343C` + `grain.svg` dokusu (320 px karo, alan/420 nokta, yarıçap 0.75, %40 beyaz %5, kalanı siyah %10,
  tohum 7; oyundaki `GameBackground` kuralı).
- **Üst çubuk:** yapışkan, 60 px, `#172429` %92 + bulanıklık, altında 1 px `#F6EFE1` %8. Solda ikon (34 px, köşe 8) + "Gridkind"
  adı ("Grid" `#F6EFE1`, "kind" harfleri `#7BC47F` `#6FA8DC` `#F2C14E` `#E8894A`, 900 ağırlık); sağda Home · How to play · Support ·
  Privacy (seçili hardal `#F2C14E`) ve krem küçük dil düğmesi (TR/EN). 620 px altında "Home" ve ad gizli.
- **Düğme** (`GameButtonStyle`): yüz + üstte %10 beyaz açıklık + 1 px kenar, altında yan kalınlık (`box-shadow`, 6 px; büyükte 7)
  ve gölge; basılınca yüz kalınlığa gömülür. Türler: ahşap `#8A5E3E`/`#5A3B26` beyaz yazı, hardal `#F2C14E`/`#B98A22`/`#3D2A05`,
  yeşil, krem `#FFFBF2`/`#CDBC98`/`#22303C`.
- **Levha** (`GamePanel`): krem `#FFFBF2`, köşe 26, kalınlık 8 px `#CDBC98`, gölge siyah %25.
- **Logo** (oyun §6.8.3): Zeki SVG (`zeki()`, §6.8.2 ölçüleriyle 100 birimlik çerçeve, −4° eğik, gösterme hali, S Kolay yeşili,
  gözler 3.6 sn'de bir kırpar) + 46×50 krem harf levhaları (köşe 12, kalınlık 5, 34 px 900, renkler Orta, Zor, Uzman, Usta,
  Kolay; ±4° eğik, ±3 px salınım, harf başına faz). Dar ekranda harfler 38×42, 360 px altında 32×36.
- **Tahta** (`BoardView`): en çok 440 px; ceviz tepsi `#7A5236`, kalınlık `#4E3321`, köşe %5, kutular arası max(3 px, %1.2);
  dama desenli krem kutular `#FBF6EA`/`#F4EBD8`, kalınlık `#D6C6A5`, hücre çizgisi `#E5D9BF`; verilen rakam 900 `#22303C`,
  oyuncu rakamı 700 kobalt `#2D5DA8`. Ölçüler kap sorgusu birimiyle (`cqw`).
- **Demo basamakları** (`site.js`): 1 kutu zemini `#F9E0C4`; 2 hedef hücre hardal seçili + turuncu `#D9702A` halka, tahtadaki
  aynı rakamlar soluk kobalt `#D6E2F0` (oyunda boş hücre seçiliyken yoktur; sitede nedeni göstermek için eklendi); 3 rakam
  zıplayarak yerleşir, kutuda uzaklığa göre parıltı dalgası (`#F5D06F`, 0.045 sn adım). Kendiliğinden ilerler (3.6 sn, sonda 4.2
  sn bekleyip başa döner), yalnız demo yarısı görünürken; düğmeye basılınca kendiliğinden ilerleme durur. Basamak çipleri açılan
  basamağa göre turuncu olur.
- Levhalar sayfa kaydıkça alttan belirir (`.rise`, IntersectionObserver; `html.js` sınıfı başta satır içi betikle konur, JS yoksa
  her şey görünür). "Hareketi azalt" açıkken salınım, göz kırpma, belirme, zıplama, parıltı ve kendiliğinden ilerleme yok.
- Yazı tipi yuvarlak (`ui-rounded`, SF Pro Rounded, Arial Rounded); içerik en fazla 1000 px, metin sayfaları 800 px.
- Alt bilgi: `#172429` zemin, "© 2026 Muhammed Ünal" · e-posta · How to play · Support · Privacy.
- Sitede uzun tire (—) kullanılmaz (kullanıcının genel kuralı).

## Yapılacaklar

- Ekran görüntüleri: App Store görselleri (`app-store-tasarla`) hazırlanınca yuvalara yüklenecek (yukarıdaki adımlar).
- App Store bağlantısı: yayından sonra pasif düğme gerçek bağlantı olur.
- GitHub reposu açılıp ilk push ve Pages ayarı (kullanıcı).
- **app-ads.txt:** AdMob, geliştirici sitesinin alan adı kökünde arar (`https://git-muhammedunal.github.io/app-ads.txt`); bu
  site alt yolda olduğu için buraya konmaz. Floelings ile ortak `git-muhammedunal.github.io` reposunun köküne Gridkind'in
  yayıncı satırı eklenir (oyun §20).

## Karar kaydı

- **17 Ara 2026:** site kuruldu (kullanıcı: "floelings için yaptığımız site gibi"). Floelings düzeni (tek betik, iki dil, dört sayfa,
  gizlilik metni oyun belgesinden) korundu; görünüm Floelings'in buz dünyası değil, Gridkind'in masa oyunu sahnesi. Canlı demo
  Floelings'teki gibi oyunun kendi motoru değil, oyunun koç cümleleriyle oynayan küçük bir ipucu canlandırması (ürünün farkı
  üç basamaklı ipucu olduğu için). Ekran görüntüsü yuvaları boş bırakıldı (kullanıcı kararı); Talkty'deki JS kaydırıcı yerine
  JS'siz yatay kaydırmalı sıra seçildi (beş görselde yeterli, görseller gelince değişmeden çalışır).
