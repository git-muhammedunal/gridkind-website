"""Gridkind sitesini üretir: İngilizce sayfalar kökte, Türkçe sayfalar tr/ altında.

Kullanım (sitenin kökünden):
    python3 -I tools/build.py [../gridkind/docs/16-gizlilik.md]

Sayfa metinleri aşağıdaki sözlüklerdedir (INDEX, GUIDE, SUPPORT). Gizlilik politikasının metni elle yazılmaz: oyun
reposundaki docs/16-gizlilik.md'nin §16.1 (Türkçe) ve §16.2 (İngilizce) alıntı bloklarından birebir üretilir.
Ana sayfadaki ipucu demosunun bulmacası ve adımı bu betikteki küçük çözücüyle bulunur ve doğrulanır.
"""
import html
import json
import math
import pathlib
import random
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRIVACY_SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "gridkind" / "docs" / "16-gizlilik.md"
EMAIL = "muhammedunal.dev@gmail.com"
BASE = "https://git-muhammedunal.github.io/gridkind-website/"
CSS_VERSION = "3"  # style.css ya da site.js değişince bir artır (Pages önbelleği 10 dk)
YEAR = "2026"

# Oyunun renkleri (gridkind/Sudoku/UI/Theme.swift, docs/06 §6.2)
LEVEL_COLORS = ["#4E9A5A", "#3F7FB8", "#C99124", "#C9652A", "#B23C34"]  # Kolay, Orta, Zor, Uzman, Usta
KIND_COLORS = ["#7BC47F", "#6FA8DC", "#F2C14E", "#E8894A"]  # "kind" harfleri (GridkindWordmark)
TILE, TILE_SIDE, INK = "#FBF6EA", "#D6C6A5", "#22303C"

# ---------------------------------------------------------------- metinler

UI = {
    "en": {
        "other": "tr", "other_label": "TR", "other_title": "Türkçe",
        "home": "Home", "guide": "How to play", "support": "Support", "privacy": "Privacy",
    },
    "tr": {
        "other": "en", "other_label": "EN", "other_title": "English",
        "home": "Ana sayfa", "guide": "Nasıl oynanır", "support": "Destek", "privacy": "Gizlilik",
    },
}

# Metinler oyunun mağaza metninden (docs/17 §17.3, §17.4) ve kurallarından (docs/02, §10, §15) uyarlandı.
INDEX = {
    "en": {
        "title": "Gridkind: Sudoku Coach",
        "description": "Gridkind is a calm sudoku with a coach that teaches instead of telling. Hints show where to look, then the technique, and only then the answer. No penalties, no ads while you play, works offline.",
        "tagline": "Sudoku with a coach that teaches, not tells.",
        "cta": "Coming soon to the App Store",
        "demo_h": "Shows the way, not the answer",
        "demo_p": "Stuck? Ask for a hint and the coach answers in three steps. Most of the time the first one is enough.",
        "coach": "Coach",
        "steps": ["Where to look", "Which technique", "The answer"],
        "idle": "Stuck? Tap Hint. I'll show you where to look first.",
        "hint_btn": "Hint", "again_btn": "Again",
        "screens_h": "A look inside",
        "screens_note": "Screenshots arrive with the App Store release.",
        "screens": ["Learn sudoku as you play", "No penalties, just play", "Shows the way, not the answer", "Wonder why? Just ask", "A coach that knows you", "A new puzzle every day", "Learn something with every puzzle"],
        "cards": [
            ("No penalties", "Mistakes never end your game. No lives, no countdown, no mistake counter, no ads while you play. Showing mistakes is your choice."),
            ("Ask why", "Long-press an empty cell and ask why a digit can or can't go there. The coach answers from the board itself."),
            ("A coach that knows you", "The game notices which techniques you miss and suggests a puzzle to practice them. As you learn a technique, its hints fade away on their own."),
            ("Honest puzzles", "Every puzzle has exactly one solution and never needs guessing. Five levels, rated by the hardest technique the puzzle really needs."),
            ("A new puzzle every day", "The daily puzzle is the same for everyone. Keep your streak and compare times on Game Center."),
            ("On your device, offline", "The coach's explanations come straight from the game's own puzzle engine, so they are always correct. No account, no internet needed."),
        ],
        "plans": [
            ("Free", ["The daily puzzle, every day", "Easy and Medium levels", "The whole coach: hints and \u201cWhy?\u201d", "Master mode, statistics and the technique map"]),
            ("Full version", ["One-time purchase, no subscription", "Hard, Expert and Master levels", "Practice the techniques you miss", "No ads at all"]),
        ],
        "plans_note": "The free version shows a small ad only after a puzzle and on the pause screen. The free part will never shrink.",
        "req": ("Requirements", "iPhone or iPad with iOS 26 or iPadOS 26 or later. English and Turkish."),
        "link_card": ("New to sudoku?", "The rules, the controls and every technique the coach teaches."),
    },
    "tr": {
        "title": "Gridkind: Sudoku Koçu",
        "description": "Gridkind, cevabı söylemeyen, öğreten bir koçla oynanan sakin bir sudoku. İpucu önce nereye bakacağını, sonra tekniği, en son cevabı gösterir. Ceza yok, oyun sırasında reklam yok, internetsiz çalışır.",
        "tagline": "Cevabı söylemeyen, öğreten bir koçla sudoku.",
        "cta": "Yakında App Store'da",
        "demo_h": "Cevabı değil yolu gösterir",
        "demo_p": "Takıldın mı? İpucu iste, koç üç basamakta yanıt versin. Çoğu zaman ilki yeter.",
        "coach": "Koç",
        "steps": ["Nereye bak", "Hangi teknik", "Cevap"],
        "idle": "Takıldın mı? İpucu'na dokun. Önce nereye bakacağını göstereyim.",
        "hint_btn": "İpucu", "again_btn": "Yeniden",
        "screens_h": "Oyundan görüntüler",
        "screens_note": "Ekran görüntüleri App Store'a çıkışla birlikte gelecek.",
        "screens": ["Sudokuyu oynayarak öğren", "Ceza yok, rahat oyna", "Cevabı değil, yolu gösterir", "Neden olmaz? Sor, anlatsın", "Seni tanıyan bir koç", "Her gün yeni bulmaca", "Her bulmacada yeni bir şey öğren"],
        "cards": [
            ("Ceza yok", "Hata oyunu bitirmez. Can yok, geri sayım yok, hata sayacı yok, oynarken reklam yok. Hataları göstermek senin seçimin."),
            ("Neden diye sor", "Boş bir hücreye basılı tut ve bir rakamın oraya neden girip giremeyeceğini sor. Koç yanıtı tahtanın kendisinden verir."),
            ("Seni tanıyan koç", "Oyun hangi teknikleri kaçırdığını fark eder ve onları çalışman için bulmaca önerir. Bir tekniği öğrendikçe ona ait ipuçları kendiliğinden azalır."),
            ("Dürüst bulmacalar", "Her bulmacanın tek çözümü vardır ve tahmin gerektirmez. Beş seviye, bulmacanın gerçekten gerektirdiği en zor tekniğe göre."),
            ("Her gün yeni bulmaca", "Günün bulmacası herkes için aynı. Serini sürdür, süreni Game Center'da karşılaştır."),
            ("Cihazında, internetsiz", "Koçun açıklamaları oyunun kendi bulmaca motorundan gelir, bu yüzden her zaman doğrudur. Hesap ve internet gerekmez."),
        ],
        "plans": [
            ("Ücretsiz", ["Her gün günün bulmacası", "Kolay ve Orta seviyeler", "Koçun tamamı: ipucu ve \u201cNeden?\u201d", "Usta modu, istatistik ve teknik haritası"]),
            ("Tam sürüm", ["Tek seferlik satın alma, abonelik yok", "Zor, Uzman ve Usta seviyeleri", "Kaçırdığın teknikleri çalışma", "Hiç reklam yok"]),
        ],
        "plans_note": "Ücretsiz sürümde küçük bir reklam yalnız bulmaca bitince ve duraklatma ekranında görünür. Ücretsiz kısım hiçbir zaman daralmaz.",
        "req": ("Gereksinimler", "iOS 26 ya da iPadOS 26 veya üzeri iPhone ya da iPad. Türkçe ve İngilizce."),
        "link_card": ("Sudokuya yeni mi başlıyorsun?", "Kurallar, kontroller ve koçun öğrettiği bütün teknikler."),
    },
}

# Koçun ipucu cümleleri: gridkind/Sudoku/Coach/CoachTemplates.swift (look, technique, answer; gizli tek, kutu) ile birebir.
def coach_lines(lang: str, box: int, digit: int) -> list[str]:
    if lang == "tr":
        return [f"{box}. kutuya bak. Bir rakamın burada gidebileceği tek bir yer kaldı.",
                f"Gizli tek: {box}. kutuda {digit} rakamının girebileceği tek yer işaretli hücre.",
                f"Cevap: işaretli hücreye {digit} yerleşti."]
    return [f"Look at box {box}. One digit has only one place left to go here.",
            f"Hidden Single: in box {box}, the marked cell is the only place for {digit}.",
            f"Answer: {digit} goes in the marked cell."]


# Teknik adları CoachTemplates.techniqueName ile, seviyeler Technique.level ile aynı.
TECHNIQUES = [
    (0, [("Naked Single", "Tek aday", "If a cell's row, column and box leave room for only one digit, that digit goes there.", "Bir hücreye satırı, sütunu ve kutusu yüzünden yalnız tek bir rakam girebiliyorsa o rakam oraya yazılır."),
         ("Hidden Single", "Gizli tek", "If a digit has only one place left in a row, column or box, it goes there.", "Bir satırda, sütunda ya da kutuda bir rakamın gidebileceği tek bir yer kaldıysa rakam oraya yazılır.")]),
    (1, [("Pointing", "İşaretleyen", "If a digit's candidates in a box all sit in one row or column, remove it from the rest of that line outside the box.", "Bir rakamın kutudaki adayları tek bir satır ya da sütunda dizildiyse o rakam bu çizginin kutu dışındaki hücrelerinden silinir."),
         ("Claiming", "Sahiplenen", "If a digit's candidates in a row or column all fall inside one box, remove it from the rest of that box.", "Bir rakamın satırdaki ya da sütundaki adayları tek bir kutuda toplandıysa o rakam kutunun diğer hücrelerinden silinir."),
         ("Naked Pair", "İkili", "Two cells in a house that hold only the same two candidates own those digits; remove them from the rest of the house.", "Bir evde yalnız aynı iki adayı taşıyan iki hücre o rakamların sahibidir; bu rakamlar evin öteki hücrelerinden silinir.")]),
    (2, [("Hidden Pair", "Gizli ikili", "If two digits can only go in the same two cells of a house, the other candidates in those cells are removed.", "İki rakam bir evde yalnız aynı iki hücreye girebiliyorsa o hücrelerdeki öteki adaylar silinir."),
         ("Naked Triple", "Üçlü", "Three cells that together hold only three candidates own those digits in their house.", "Toplam yalnız üç aday taşıyan üç hücre, bu rakamların evdeki sahibidir."),
         ("Hidden Triple", "Gizli üçlü", "If three digits can only go in the same three cells of a house, the other candidates in those cells are removed.", "Üç rakam bir evde yalnız aynı üç hücreye girebiliyorsa o hücrelerdeki öteki adaylar silinir.")]),
    (3, [("X-Wing", "X-Wing", "A digit sits in the same two columns in two rows, so it is removed from the rest of those columns.", "Bir rakam iki satırda aynı iki sütunda kalınca o sütunların öteki hücrelerinden silinir."),
         ("Y-Wing", "Y-Wing", "A middle cell and two wings: either way one wing gets the digit, so cells that see both wings lose it.", "Bir orta hücre ve iki kanat: hangisi olursa olsun kanatlardan biri o rakamı alır, iki kanadı birden gören hücrelerden silinir.")]),
    (4, [("Swordfish", "Swordfish", "X-Wing with three rows and three columns.", "Üç satır ve üç sütunla X-Wing."),
         ("XYZ-Wing", "XYZ-Wing", "Either the middle cell or one of its wings must hold the digit, so cells that see all three lose it.", "Orta hücre ya da kanatlarından biri mutlaka o rakamı alır; üçünü birden gören hücrelerden silinir.")]),
]
LEVELS = {"en": ["Easy", "Medium", "Hard", "Expert", "Master"], "tr": ["Kolay", "Orta", "Zor", "Uzman", "Usta"]}

GUIDE = {
    "en": {
        "title": "How to play Gridkind",
        "description": "Sudoku rules, Gridkind's controls, the three-step hint, \u201cWhy?\u201d, master mode and the twelve techniques the coach teaches.",
        "h1": "How to play",
        "lead": "Sudoku in a minute, then everything the coach can do for you.",
        "sections": [
            ("The rules", "Fill the 9×9 grid so that every row, every column and every 3×3 box holds the digits 1 to 9 exactly once. The dark digits are given and never change. Every Gridkind puzzle has exactly one solution and can be solved by logic alone, without guessing."),
            ("Placing digits", "Tap a cell, then tap a digit. Tapping the same digit again clears it. Prefer digit first? Press and hold a digit to lock it, then tap cells to fill them; tap the digit again to unlock. Undo and redo have no limit and your game saves itself."),
            ("Notes", "Turn on Notes and digits go into the cell as small candidates. When you place a digit, the same digit disappears from the notes in its row, column and box (you can turn this off in settings)."),
            ("Mistakes", "A wrong digit never ends the game. With Show mistakes on, a digit that breaks the solution turns red; turn it off and mistakes only show once the board is full. Two equal digits in one row, column or box are always marked, because that breaks the rules."),
            ("Hints in three steps", "Hint never gives the answer first. Step one shows where to look. Step two names the technique and marks the cells. Only step three places the digit or removes candidates. If you find the digit yourself after step one, it counts as yours."),
            ("Ask \u201cWhy?\u201d", "Long-press an empty cell and pick a digit. If a 5 is already in that row, column or box, the coach shows you where. If the rules allow it, the coach only says so; tap Show reasoning to learn whether it's right and why (that counts as one hint step)."),
            ("Technique map and For you", "Every technique you meet goes on your map: Up next, Learning, Learned. Learn a technique and its hints get shorter. For you on the home page suggests a practice puzzle for the technique you miss most."),
            ("Master mode", "Turn on Master mode on the home page for new games: no hints, no highlights, no mistake marks. If you get stuck, you can turn it off from the in-game settings."),
            ("Daily puzzle", "A new puzzle every day, the same for everyone. Solve it without hints and your time goes to the Game Center leaderboard. Solve it every day to grow your streak."),
            ("On iPad", "Use a keyboard: 1 to 9 place digits, Delete clears, N toggles notes and the arrow keys move. On iPadOS 27 and later you can write digits on the board with Apple Pencil; double-tap or squeeze the Pencil to toggle notes."),
        ],
        "tech_h": "The twelve techniques",
        "tech_p": "A puzzle's level is set by the hardest technique it really needs, so the label never lies.",
    },
    "tr": {
        "title": "Gridkind nasıl oynanır",
        "description": "Sudoku kuralları, Gridkind'in kontrolleri, üç basamaklı ipucu, \u201cNeden?\u201d, usta modu ve koçun öğrettiği on iki teknik.",
        "h1": "Nasıl oynanır",
        "lead": "Bir dakikada sudoku, sonra koçun senin için yapabildiği her şey.",
        "sections": [
            ("Kurallar", "9×9'luk tahtayı her satırda, her sütunda ve her 3×3 kutuda 1'den 9'a kadar rakamlar birer kez olacak şekilde doldur. Koyu rakamlar verilmiştir, değişmez. Gridkind'in her bulmacasının tek çözümü vardır ve tahmin etmeden, yalnız mantıkla çözülür."),
            ("Rakam yazmak", "Bir hücreye, sonra bir rakama dokun. Aynı rakama yeniden dokunmak siler. Önce rakamı seçmeyi mi seversin? Bir rakama basılı tutup kilitle, sonra doldurmak istediğin hücrelere dokun; kilidi açmak için rakama yeniden dokun. Geri al ve yinele sınırsızdır, oyun kendiliğinden kaydedilir."),
            ("Notlar", "Not'u aç, rakamlar hücreye küçük aday olarak girsin. Bir rakam yerleşince aynı rakam satırındaki, sütunundaki ve kutusundaki notlardan kendiliğinden silinir (ayarlardan kapatılabilir)."),
            ("Hatalar", "Yanlış rakam oyunu hiçbir zaman bitirmez. Hataları göster açıkken çözüme uymayan rakam kırmızı olur; kapatırsan hatalar yalnız tahta dolunca görünür. Bir satır, sütun ya da kutuda aynı iki rakam her zaman işaretlenir, çünkü kurala aykırıdır."),
            ("Üç basamaklı ipucu", "İpucu cevabı hiçbir zaman ilk söylemez. Birinci basamak nereye bakacağını gösterir. İkincisi tekniğin adını söyler ve hücreleri işaretler. Rakamı yalnız üçüncüsü yazar ya da adayları siler. Birinci basamaktan sonra rakamı kendin bulursan o senin sayılır."),
            ("\u201cNeden?\u201d diye sor", "Boş bir hücreye basılı tut ve bir rakam seç. O satırda, sütunda ya da kutuda zaten 5 varsa koç yerini gösterir. Kurallar izin veriyorsa koç yalnız bunu söyler; doğru olup olmadığını ve nedenini öğrenmek için Gerekçeyi göster'e dokun (bu bir ipucu basamağı sayılır)."),
            ("Teknik haritası ve Senin için", "Karşılaştığın her teknik haritana girer: Sırada, Öğreniliyor, Öğrenildi. Bir tekniği öğrenince ipuçları kısalır. Ana sayfadaki Senin için kartı, en çok kaçırdığın teknik için alıştırma bulmacası önerir."),
            ("Usta modu", "Ana sayfadan Usta modu'nu aç, yeni oyunlarda ipucu, vurgu ve hata işareti olmasın. Takılırsan oyun içindeki ayarlardan kapatabilirsin."),
            ("Günün bulmacası", "Her gün herkes için aynı, yeni bir bulmaca. İpucu almadan çözersen süren Game Center sıralamasına gider. Her gün çözerek serini büyüt."),
            ("iPad'de", "Klavye kullanabilirsin: 1-9 rakam yazar, Delete siler, N notları açıp kapatır, ok tuşları gezdirir. iPadOS 27 ve üzerinde rakamları Apple Pencil ile tahtaya yazabilirsin; Pencil'a çift dokunmak ya da sıkmak notları açıp kapatır."),
        ],
        "tech_h": "On iki teknik",
        "tech_p": "Bulmacanın seviyesi gerçekten gerektirdiği en zor tekniğe göre verilir; etiket asla yalan söylemez.",
    },
}

SUPPORT = {
    "en": {
        "title": "Gridkind Support",
        "description": "Support, contact and frequently asked questions for Gridkind.",
        "mark": "Support", "h1": "Gridkind Support",
        "meta": 'Questions, ideas or a bug to report? Write to us. The rules and controls are on the <a href="guide.html">How to play</a> page.',
        "reply": "We usually reply within a few days. In the game you can also use Settings → Contact us.",
        "faq_h": "Frequently asked questions",
        "faq": [
            ("Is Gridkind free?", "Yes. The daily puzzle, Easy and Medium levels, the whole coach (hints and \u201cWhy?\u201d), master mode, statistics and the technique map are free, and the free part will never shrink."),
            ("What does the full version add?", "It is a one-time purchase, not a subscription: Hard, Expert and Master levels, practice puzzles for the techniques you miss, and no ads at all."),
            ("Where are the ads in the free version?", "Only in two places: a small banner on the finish page after you solve a puzzle and an ad box on the pause screen. There are no ads on the home page or while the board is open. You can also choose to watch an ad to try a locked level once (up to 3 a day). Hints and the coach are never given for watching ads."),
            ("How do I restore my purchase?", "Open Settings (the gear on the home page) and tap Restore Purchases. The full version is also shared with your family if Family Sharing is on."),
            ("What happens when I make a mistake?", "Nothing bad. There are no lives and no penalties. With Show mistakes on, a wrong digit turns red; turn it off in Settings and mistakes only show once the board is full."),
            ("How do hints work?", 'Each hint has three steps: where to look, which technique, and only then the answer. Details: <a href="guide.html">How to play</a>.'),
            ("Do I need the internet?", "No. Everything, including the coach, works offline. Game Center times are sent when you are back online."),
            ("Which devices does it run on?", "iPhone and iPad with iOS 26 or iPadOS 26 or later. Writing digits with Apple Pencil needs iPadOS 27 or later."),
            ("My time doesn't show on the leaderboard.", "Only the daily puzzle solved without hints goes to Game Center (no hint steps and no \u201cWhy?\u201d reasoning). Also check that you are signed in under iPhone Settings → Game Center."),
            ("Does my progress sync between devices?", "Yes, through your own iCloud account: your game in progress, solved puzzles and technique map. Settings stay on each device."),
            ("How do I get a daily reminder?", "Open Settings and turn on Daily reminder, then pick a time. It's one quiet notification a day, and it skips days you've already solved the daily puzzle."),
            ("Can I change my ad choices?", 'Yes. Turn tracking off in iPhone Settings → Privacy &amp; Security → Tracking. In the EEA, UK and Switzerland you can also change your consent under Settings → Privacy choices. Details: <a href="privacy.html">Privacy Policy</a>.'),
            ("How do I delete my data?", 'Gridkind has no account. Deleting the game deletes the data on your device; iCloud data can be deleted in iPhone Settings → [your name] → iCloud. Details: <a href="privacy.html">Privacy Policy</a>.'),
        ],
    },
    "tr": {
        "title": "Gridkind Destek",
        "description": "Gridkind için destek, iletişim ve sık sorulan sorular.",
        "mark": "Destek", "h1": "Gridkind Destek",
        "meta": 'Soru, öneri ya da hata bildirimi için bize yaz. Kurallar ve kontroller <a href="guide.html">Nasıl oynanır</a> sayfasında.',
        "reply": "Genellikle birkaç gün içinde yanıt verilir. Oyunda Ayarlar → Bize yaz da kullanılabilir.",
        "faq_h": "Sık sorulanlar",
        "faq": [
            ("Gridkind ücretsiz mi?", "Evet. Günün bulmacası, Kolay ve Orta seviyeler, koçun tamamı (ipucu ve \u201cNeden?\u201d), usta modu, istatistik ve teknik haritası ücretsizdir; ücretsiz kısım hiçbir zaman daralmaz."),
            ("Tam sürüm ne ekler?", "Abonelik değil, tek seferlik bir satın almadır: Zor, Uzman ve Usta seviyeleri, kaçırdığın teknikler için alıştırma bulmacaları ve hiç reklam olmaması."),
            ("Ücretsiz sürümde reklam nerede?", "Yalnız iki yerde: bulmacayı çözünce açılan bitiş sayfasında küçük bir banner ve duraklatma ekranında bir reklam kutusu. Ana sayfada ve tahta açıkken reklam yok. İstersen bir reklam izleyip kilitli bir seviyeyi bir kez deneyebilirsin (günde en çok 3). İpucu ve koç hiçbir zaman reklamla verilmez."),
            ("Satın alımımı nasıl geri yüklerim?", "Ana sayfadaki dişliyle Ayarlar'ı aç ve Satın alımları geri yükle'ye dokun. Aile Paylaşımı açıksa tam sürüm ailenle de paylaşılır."),
            ("Hata yapınca ne olur?", "Kötü bir şey olmaz. Can ve ceza yok. Hataları göster açıkken yanlış rakam kırmızı olur; Ayarlar'dan kapatırsan hatalar yalnız tahta dolunca görünür."),
            ("İpucu nasıl çalışır?", 'Her ipucu üç basamaklıdır: nereye bak, hangi teknik ve en son cevap. Ayrıntı: <a href="guide.html">Nasıl oynanır</a>.'),
            ("İnternet gerekiyor mu?", "Hayır. Koç dahil her şey internetsiz çalışır. Game Center süreleri bağlantı gelince gönderilir."),
            ("Hangi cihazlarda çalışır?", "iOS 26 ya da iPadOS 26 veya üzeri iPhone ve iPad. Rakamları Apple Pencil ile yazmak için iPadOS 27 ya da üzeri gerekir."),
            ("Sürem sıralamada görünmüyor.", "Game Center'a yalnız ipucu almadan çözülen günün bulmacası gider (ipucu basamağı ve \u201cNeden?\u201d gerekçesi olmadan). iPhone Ayarlar → Game Center'dan giriş yaptığını da kontrol et."),
            ("İlerlemem cihazlar arasında eşitlenir mi?", "Evet, kendi iCloud hesabınla: devam eden oyunun, çözdüğün bulmacalar ve teknik haritan. Ayarlar her cihazda ayrı kalır."),
            ("Günlük hatırlatmayı nasıl açarım?", "Ayarlar'ı aç, Günlük hatırlatma'yı aç ve bir saat seç. Günde tek, sessiz bir bildirimdir; günün bulmacasını çözdüğün gün gelmez."),
            ("Reklam tercihlerimi değiştirebilir miyim?", 'Evet. iPhone Ayarlar → Gizlilik ve Güvenlik → İzleme\'den izni kapatabilirsin. AEA, Birleşik Krallık ve İsviçre\'de oyunda Ayarlar → Gizlilik seçenekleri\'nden onayını da değiştirebilirsin. Ayrıntı: <a href="privacy.html">Gizlilik Politikası</a>.'),
            ("Verilerimi nasıl silerim?", 'Gridkind\'de hesap yok. Oyunu silince cihazdaki veriler silinir; iCloud\'daki veriler iPhone Ayarlar → [adın] → iCloud\'dan silinebilir. Ayrıntı: <a href="privacy.html">Gizlilik Politikası</a>.'),
        ],
    },
}

PRIVACY = {
    "en": {"mark": "Privacy", "heading": "### 16.2", "description": "What data Gridkind handles, where it is stored and your rights.",
           "updated": "Last updated", "contact": "Contact",
           "re": r"\*\*(.+?)\*\* · Last updated: (.+?) · Contact: (.+)"},
    "tr": {"mark": "Gizlilik", "heading": "### 16.1", "description": "Gridkind'in hangi verileri işlediği, nerede sakladığı ve haklarınız.",
           "updated": "Son güncelleme", "contact": "İletişim",
           "re": r"\*\*(.+?)\*\* · Son güncelleme: (.+?) · İletişim: (.+)"},
}

# Ekran görüntüleri: App Store görselleri hazırlanınca dosyalar assets/screens/ altına konur ve buraya yazılır
# (sıra INDEX[...]["screens"] başlıklarıyla aynı; dil başına ayrı dosya). None olan yuva boş çerçeve olarak çizilir.
SCREENS = {
    "en": ["en-01-giris.jpg", "en-02-oyun.jpg", "en-03-ipucu.jpg", "en-04-neden.jpg", "en-05-harita.jpg", "en-06-seri.jpg", "en-07-bitis.jpg"],
    "tr": ["tr-01-giris.jpg", "tr-02-oyun.jpg", "tr-03-ipucu.jpg", "tr-04-neden.jpg", "tr-05-harita.jpg", "tr-06-seri.jpg", "tr-07-bitis.jpg"],
}

PAGES = ["index.html", "guide.html", "support.html", "privacy.html"]
NAV = [("index.html", "home"), ("guide.html", "guide"), ("support.html", "support"), ("privacy.html", "privacy")]

# ---------------------------------------------------------------- ipucu demosunun bulmacası

PUZZLE = (
    "530070000"
    "600195000"
    "098000060"
    "800060003"
    "400803001"
    "700020006"
    "060000280"
    "000419005"
    "000080079"
)


def peers(i: int) -> set[int]:
    r, c = divmod(i, 9)
    b = (r // 3) * 3 * 9 + (c // 3) * 3
    s = {r * 9 + k for k in range(9)} | {k * 9 + c for k in range(9)}
    s |= {b + dr * 9 + dc for dr in range(3) for dc in range(3)}
    s.discard(i)
    return s


def candidates(grid: list[int], i: int) -> set[int]:
    return set(range(1, 10)) - {grid[p] for p in peers(i)} if grid[i] == 0 else set()


def solutions(grid: list[int], limit: int = 2) -> list[list[int]]:
    found = []

    def go(g):
        if len(found) >= limit:
            return
        empty = [i for i in range(81) if g[i] == 0]
        if not empty:
            found.append(g[:])
            return
        i = min(empty, key=lambda k: len(candidates(g, k)))
        for d in sorted(candidates(g, i)):
            g[i] = d
            go(g)
            g[i] = 0

    go(grid[:])
    return found


def hint_step() -> dict:
    """Kutuda gizli tek (tek aday olmayan) arar: en çok boş hücreli kutudaki ilk adım. Çözümle doğrulanır."""
    grid = [int(ch) for ch in PUZZLE]
    sols = solutions(grid)
    assert len(sols) == 1, "demo bulmacasının tek çözümü olmalı"
    sol = sols[0]
    best = None
    for box in range(9):
        cells = [(box // 3) * 27 + (box % 3) * 3 + dr * 9 + dc for dr in range(3) for dc in range(3)]
        empties = [i for i in cells if grid[i] == 0]
        for d in range(1, 10):
            spots = [i for i in empties if d in candidates(grid, i)]
            if len(spots) == 1 and len(candidates(grid, spots[0])) > 1:
                score = (len(empties), -box, -d)
                if best is None or score > best[0]:
                    best = (score, box, spots[0], d)
    assert best, "demo bulmacasında kutu gizli teki bulunamadı"
    _, box, cell, digit = best
    assert sol[cell] == digit
    return {"grid": grid, "box": box, "cell": cell, "digit": digit}


# ---------------------------------------------------------------- oyunun çizimleri (SVG)


def zeki(mood: str = "idle", tint: str = LEVEL_COLORS[0], cls: str = "zeki", view: str = "0 0 100 100") -> str:
    """Koç Zeki (gridkind/Sudoku/UI/Zeki.swift, docs/06 §6.8.2): logonun "S" levhası; 100 birimlik çerçeve."""
    k = 0.9
    side = TILE_SIDE
    legs = "".join(f'<rect x="{x}" y="68" width="11" height="14" rx="5" fill="{side}"/>' for x in (34, 55))

    def arm(sx, hand, ctrl, finger=False):
        hx, hy = hand
        out = f'<path d="M{sx} 50Q{ctrl[0]} {ctrl[1]} {hx} {hy}" fill="none" stroke="{side}" stroke-width="5" stroke-linecap="round"/>'
        if finger:
            out += f'<path d="M{hx} {hy}l5 -5" stroke="{side}" stroke-width="3.4" stroke-linecap="round"/>'
        return out + f'<circle cx="{hx}" cy="{hy}" r="3.75" fill="{side}"/><circle cx="{hx - .6:g}" cy="{hy - .6:g}" r="2.5" fill="{TILE}"/>'

    left = arm(24, (15, 65), (14, 52))
    right = arm(76, (89, 38), (88, 52), finger=True) if mood == "pointing" else arm(76, (85, 65), (86, 52))
    shift = 0.022 * k * 100 if mood == "pointing" else 0
    ex = [50 - 13 * k + shift, 50 + 13 * k + shift]
    eyes = "".join(
        f'<ellipse cx="{x:.2f}" cy="47" rx="{10.5 * k / 2:.2f}" ry="{14 * k / 2:.2f}" fill="{INK}"/>'
        f'<circle cx="{x + 2 * k:.2f}" cy="{47 - 3 * k:.2f}" r="{4 * k / 2:.2f}" fill="#fff"/>' for x in ex)
    blush = "".join(f'<ellipse cx="{50 + s * 21.5 * k:.2f}" cy="{49 + 11 * k:.2f}" rx="{12 * k / 2:.2f}" ry="{7 * k / 2:.2f}" fill="#F2A08A"/>' for s in (-1, 1))
    cy, r = 49 + 3.5 * k, 9 * k
    a, b = math.radians(35), math.radians(145)
    smile = (f'<path d="M{50 + shift + r * math.cos(a):.2f} {cy + r * math.sin(a):.2f}A{r:.2f} {r:.2f} 0 0 1 '
             f'{50 + shift + r * math.cos(b):.2f} {cy + r * math.sin(b):.2f}" fill="none" stroke="{INK}" stroke-width="{3.8 * k:.2f}" stroke-linecap="round"/>')
    return (f'<svg class="{cls}" aria-hidden="true" viewBox="{view}"><g transform="rotate(-4 50 50)">{legs}{left}{right}'
            f'<rect x="22" y="13" width="56" height="61" rx="14.6" fill="{side}"/>'
            f'<rect x="22" y="8" width="56" height="61" rx="14.6" fill="{TILE}"/>'
            f'<text x="50" y="23.5" dominant-baseline="central" text-anchor="middle" font-size="27" font-weight="900" fill="{tint}">S</text>'
            f'{blush}<g class="eyes">{eyes}</g>{smile}</g></svg>')


def game_logo() -> str:
    """GameLogo (docs/06 §6.8.3): Zeki + U D O K U levhaları; renkler zorluk 1, 2, 3, 4, 0."""
    tiles = "".join(
        f'<span class="lt" style="--c:{LEVEL_COLORS[ci]};--r:{4 if n % 2 == 0 else -4}deg;--i:{n + 1}">{ch}</span>'
        for n, (ch, ci) in enumerate(zip("UDOKU", (1, 2, 3, 4, 0))))
    return f'<div class="logo" aria-hidden="true">{zeki("pointing", view="10 0 80 82", cls="zeki logo-zeki")}{tiles}</div>'


def wordmark(tag: str = "span", cls: str = "wordmark") -> str:
    """GridkindWordmark: "Grid" masa yazısı rengi + "kind" harf harf renkli."""
    kind = "".join(f'<span style="color:{c}">{ch}</span>' for ch, c in zip("kind", KIND_COLORS))
    return f'<{tag} class="{cls}" aria-label="Gridkind"><span aria-hidden="true">Grid{kind}</span></{tag}>'


def grain_svg() -> str:
    """Masa dokusu (GameBackground): alan / 420 kadar 1.5 pt nokta, %40 açık beyaz %5, kalanı siyah %10; tohum 7."""
    rnd = random.Random(7)
    size = 320
    dots = []
    for _ in range(size * size // 420):
        x, y = rnd.uniform(0, size), rnd.uniform(0, size)
        fill = 'fill="#fff" fill-opacity=".05"' if rnd.random() < 0.4 else 'fill="#000" fill-opacity=".1"'
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r=".75" {fill}/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">{"".join(dots)}</svg>\n'


_S = 'fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "play": '<path d="M6 3.600c0-1.600 1.700-2.500 3.100-1.700l11 7.100c1.300.8 1.300 2.700 0 3.500l-11 7.100C7.700 20.500 6 19.500 6 18Z"/>',
    "book": f'<path d="M12 6.500C10 4.800 7 4 3.500 4v14c3.500 0 6.500.8 8.500 2.500 2-1.700 5-2.500 8.500-2.500V4C17 4 14 4.800 12 6.500ZM12 6.500v14" {_S}/>',
    "bulb": f'<path d="M9 18h6M10 21.500h4M12 2.500a6.500 6.500 0 0 0-4 11.600c.7.600 1 1.300 1 2.200V17h6v-.7c0-.9.300-1.600 1-2.200A6.500 6.500 0 0 0 12 2.500Z" {_S}/>',
    "lock": '<path fill-rule="evenodd" d="M7 10V7.500a5 5 0 0 1 10 0V10h.5A2.500 2.500 0 0 1 20 12.500v7A2.500 2.500 0 0 1 17.500 22h-11A2.500 2.500 0 0 1 4 19.500v-7A2.500 2.500 0 0 1 6.500 10Zm2.600 0h4.800V7.500a2.400 2.400 0 0 0-4.800 0Z"/>',
    "check": f'<path d="M5 12.500l4.500 4.500L19 7.500" {_S}/>',
}


def icon(name: str) -> str:
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">{ICONS[name]}</svg>'


def button(inner: str, kind: str, href: str = "", cls: str = "", attrs: str = "") -> str:
    """GameButtonStyle: yüz + yan kalınlık + gölge; basılınca yüz kalınlığa gömülür."""
    if href:
        return f'<a class="btn {kind} {cls}" href="{href}"{attrs}>{inner}</a>'
    return f'<button type="button" class="btn {kind} {cls}"{attrs}>{inner}</button>'


def panel(inner: str, cls: str = "", tag: str = "div") -> str:
    return f'<{tag} class="panel {cls}">{inner}</{tag}>'


def board(data: dict, lang: str) -> str:
    """BoardView: ceviz tepsi, dama desenli dokuz krem kutu levhası, ince hücre çizgileri."""
    g = data["grid"]
    boxes = []
    for box in range(9):
        cells = []
        for dr in range(3):
            for dc in range(3):
                i = (box // 3) * 27 + (box % 3) * 3 + dr * 9 + dc
                v = str(g[i]) if g[i] else ""
                cls = "c given" if g[i] else "c"
                cells.append(f'<span class="{cls}" data-i="{i}" data-d="{g[i]}"><b>{v}</b></span>')
        boxes.append(f'<div class="box{" alt" if box % 2 else ""}" data-box="{box}">{"".join(cells)}</div>')
    label = "Sudoku board with a hint" if lang == "en" else "İpucu gösterilen sudoku tahtası"
    return f'<div class="board" role="img" aria-label="{label}"><div class="tray">{"".join(boxes)}</div></div>'


# ---------------------------------------------------------------- iskelet


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def page(lang: str, name: str, title: str, description: str, main: str) -> str:
    ui = UI[lang]
    a = "" if lang == "en" else "../"
    target = "" if name == "index.html" else name
    other_href = ("tr/" if lang == "en" else "../") + target
    nav = []
    for href, key in NAV:
        cur = ' aria-current="page"' if href == name else ""
        link = "./" if href == "index.html" else href
        cls = ' class="home"' if key == "home" else ""
        nav.append(f'        <li{cls}><a href="{link}"{cur}>{esc(ui[key])}</a></li>')
    nav.append(f'        <li><a class="btn cream lang" href="{other_href}" hreflang="{ui["other"]}" lang="{ui["other"]}" title="{ui["other_title"]}">{ui["other_label"]}</a></li>')
    en_abs = BASE + target
    tr_abs = BASE + "tr/" + target
    footer = " · ".join(f'<a href="{h}">{esc(ui[k])}</a>' for h, k in NAV[1:])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="alternate" hreflang="en" href="{en_abs}">
  <link rel="alternate" hreflang="tr" href="{tr_abs}">
  <link rel="alternate" hreflang="x-default" href="{en_abs}">
  <meta name="theme-color" content="#172429">
  <link rel="icon" type="image/png" href="{a}assets/favicon.png">
  <link rel="apple-touch-icon" href="{a}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{a}assets/style.css?v={CSS_VERSION}">
  <script>document.documentElement.classList.add("js")</script>
  <script src="{a}assets/site.js?v={CSS_VERSION}" defer></script>
</head>
<body{' class="home"' if name == "index.html" else ""}>
  <nav class="nav">
    <div class="wrap">
      <a class="brand" href="./"><img src="{a}assets/logo.png" alt="">{wordmark()}</a>
      <ul>
{chr(10).join(nav)}
      </ul>
    </div>
  </nav>

{main}

  <footer>
    <div class="wrap">
      <span>© {YEAR} Muhammed Ünal</span>
      <span><a href="mailto:{EMAIL}">{EMAIL}</a> · {footer}</span>
    </div>
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------- sayfalar


def text_block(h: str, p: str) -> str:
    return f"<h2>{esc(h)}</h2><p>{esc(p)}</p>"


def screens(lang: str) -> str:
    t = INDEX[lang]
    a = "" if lang == "en" else "../"
    shots = []
    for n, (file, cap) in enumerate(zip(SCREENS[lang], t["screens"]), 1):
        inner = (f'<img src="{a}assets/screens/{file}" alt="{html.escape(cap)}" width="600" height="1304" loading="lazy">'
                 if file else '<span class="slot" aria-hidden="true"></span>')
        shots.append(f'<figure class="shot{"" if file else " empty"}">{inner}{"" if file else f"<figcaption>{esc(cap)}</figcaption>"}</figure>')
    note = "" if all(SCREENS[lang]) else f'<p class="note">{esc(t["screens_note"])}</p>'
    return f"""      <section class="screens rise" aria-labelledby="screens-h">
        <h2 id="screens-h" class="table-h">{esc(t['screens_h'])}</h2>
        {note}
        <div class="shots" tabindex="0">{''.join(shots)}</div>
      </section>"""


def build_index(lang: str) -> str:
    t = INDEX[lang]
    demo = hint_step()
    lines = coach_lines(lang, demo["box"] + 1, demo["digit"])
    data = json.dumps({"box": demo["box"], "cell": demo["cell"], "digit": demo["digit"], "idle": t["idle"],
                       "lines": lines, "hint": t["hint_btn"], "again": t["again_btn"]}, ensure_ascii=False)
    steps = "".join(f'<li><span>{n}</span>{esc(s)}</li>' for n, s in enumerate(t["steps"], 1))
    coach = panel(f"""<div class="coach-head">{zeki("pointing", LEVEL_COLORS[0], "zeki coach-zeki")}<span class="badge">{esc(t['coach'])}</span></div>
          <ol class="steps">{steps}</ol>
          <p class="say" aria-live="polite">{esc(t['idle'])}</p>
          {button(f'{icon("bulb")}<span>{esc(t["hint_btn"])}</span>', "gold", cls="hint-btn")}""", "coach")
    cards = "\n".join(f'        <div class="rise">{panel(text_block(h, p))}</div>' for h, p in t["cards"])
    CHECK = icon("check")
    plans = "".join(
        f'<div class="rise">{panel(f"<h2>{esc(h)}</h2><ul class=ticks>" + "".join(f"<li>{CHECK}{esc(x)}</li>" for x in items) + "</ul>", "plan" + (" full" if i else ""))}</div>'
        for i, (h, items) in enumerate(t["plans"]))
    rh, rp = t["req"]
    lh, lp = t["link_card"]
    guide_btn = button(f'{icon("book")}<span>{esc(UI[lang]["guide"])}</span>', "wood", "guide.html")
    main = f"""  <header class="hero">
    {game_logo()}
    {wordmark("h1", "wordmark big")}
    <p class="tagline">{esc(t['tagline'])}</p>
    <div class="controls">
      {button(f'{icon("play")}<span>{esc(t["cta"])}</span>', "cream", cls="large soon", attrs=' aria-disabled="true" disabled')}
      {guide_btn}
    </div>
  </header>

  <main class="wrap">
    <section class="demo rise" aria-labelledby="demo-h">
      <h2 id="demo-h" class="table-h">{esc(t['demo_h'])}</h2>
      <p class="table-p">{esc(t['demo_p'])}</p>
      <div class="demo-grid" data-demo='{html.escape(data)}'>
        {board(demo, lang)}
        {coach}
      </div>
    </section>

{screens(lang)}

    <section class="cards">
{cards}
    </section>

    <section class="plans">
      {plans}
    </section>
    <p class="table-p small rise">{esc(t['plans_note'])}</p>

    <section class="trio">
      <div class="rise">{panel(text_block(rh, rp))}</div>
      <div class="rise">{panel(text_block(lh, lp) + guide_btn, "link-card")}</div>
    </section>
  </main>"""
    return page(lang, "index.html", t["title"], t["description"], main)


def build_guide(lang: str) -> str:
    t = GUIDE[lang]
    sections = "\n".join(
        f'      <div class="rise">{panel(f"<h2><span class=num style=--c:{LEVEL_COLORS[(n - 1) % 5]}>{n}</span>{esc(h)}</h2><p>{esc(p)}</p>", "lesson")}</div>'
        for n, (h, p) in enumerate(t["sections"], 1))
    rows = []
    for level, items in TECHNIQUES:
        lis = "".join(
            f'<li><strong>{esc(en if lang == "en" else tr)}</strong> {esc(den if lang == "en" else dtr)}</li>'
            for en, tr, den, dtr in items)
        rows.append(f'<div class="tech-level"><span class="lvl" style="--c:{LEVEL_COLORS[level]}">{esc(LEVELS[lang][level])}</span><ul>{lis}</ul></div>')
    main = f"""  <main class="wrap page">
    <h1 class="page-h">{esc(t['h1'])}</h1>
    <p class="table-p">{esc(t['lead'])}</p>
    <div class="lessons">
{sections}
    </div>
    <section class="rise" aria-labelledby="tech-h">
      {panel(f'<h2 id="tech-h">{esc(t["tech_h"])}</h2><p>{esc(t["tech_p"])}</p>' + "".join(rows), "techniques")}
    </section>
  </main>"""
    return page(lang, "guide.html", t["title"], t["description"], main)


def sheet(mark: str, body: str) -> str:
    return f"""  <main class="wrap page">
    <p class="page-h" aria-hidden="true">{esc(mark)}</p>
    <article class="panel sheet">
{body}
    </article>
  </main>"""


def build_support(lang: str) -> str:
    t = SUPPORT[lang]
    faq = "\n\n".join(f"      <dt>{esc(q)}</dt>\n      <dd>{a}</dd>" for q, a in t["faq"])
    main = sheet(t["mark"], f"""    <h1>{esc(t['h1'])}</h1>
    <p class="meta">{t['meta']}</p>

    <div class="contact">
      <p class="mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>{esc(t['reply'])}</p>
    </div>

    <h2>{esc(t['faq_h'])}</h2>
    <dl class="faq">
{faq}
    </dl>""")
    return page(lang, "support.html", t["title"], t["description"], main)


def quote_block(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(heading))
    block, seen = [], False
    for l in lines[start + 1:]:
        if l.startswith(">"):
            seen = True
            block.append(l[2:] if l.startswith("> ") else "")
        elif seen:
            break
    return block


def inline(text: str) -> str:
    t = esc(text)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(https://[^\s<]+[^\s<.,)])", r'<a href="\1">\1</a>', t)
    t = t.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return t


def build_privacy(lang: str) -> str:
    cfg = PRIVACY[lang]
    quote = quote_block(PRIVACY_SRC.read_text(encoding="utf-8"), cfg["heading"])
    m = re.match(cfg["re"], quote[0])
    title, updated = m.group(1), m.group(2)
    out, para, items = [], [], []

    def flush():
        nonlocal para, items
        if para:
            out.append("<p>" + "<br>".join(inline(p) for p in para) + "</p>")
            para = []
        if items:
            out.append("<ul>\n" + "\n".join(f"  <li>{inline(i)}</li>" for i in items) + "\n</ul>")
            items = []

    def add_text(rest: str):
        # "metin: • madde" biçiminde satır içi liste başlangıcı
        if rest.startswith("• "):
            if para:
                flush()
            items.append(rest[2:])
        elif " • " in rest:
            before, after = rest.split(" • ", 1)
            if items:
                flush()
            para.append(before)
            flush()
            items.append(after)
        elif rest:
            if items:
                flush()
            para.append(rest)

    for raw in quote[1:]:
        if not raw.strip():
            flush()
            continue
        h = re.match(r"\*\*((?:\d+\. )?[^*]+?)\.?\*\*\s*(.*)", raw)
        if h:
            flush()
            out.append(f"<h2>{esc(h.group(1))}</h2>")
            add_text(h.group(2))
            continue
        add_text(raw)
    flush()

    body = "\n    ".join("\n    ".join(b.split("\n")) for b in out)
    main = sheet(cfg["mark"], f"""    <h1>{esc(title)}</h1>
    <p class="meta">{cfg['updated']}: {esc(updated)} · {cfg['contact']}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    {body}""")
    return page(lang, "privacy.html", title, cfg["description"], main)


BUILDERS = {"index.html": build_index, "guide.html": build_guide, "support.html": build_support, "privacy.html": build_privacy}

(ROOT / "assets" / "grain.svg").write_text(grain_svg(), encoding="utf-8")
print("assets/grain.svg")
for lang in ("en", "tr"):
    folder = ROOT if lang == "en" else ROOT / "tr"
    folder.mkdir(exist_ok=True)
    for name in PAGES:
        (folder / name).write_text(BUILDERS[name](lang), encoding="utf-8")
        print(f"{'' if lang == 'en' else 'tr/'}{name}")
