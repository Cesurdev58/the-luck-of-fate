#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4–7. gün JSON dosyalarını edebi diyaloglar, response_dialogue'lar,
tek-seçenek açılımları, yoldaş/yetenek derinliği ve 6. gün zar + final dengesi ile
zenginleştirir. Mevcut tüm test sözleşmelerini korur.
"""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA_DIR = os.path.join(ROOT, "assets", "data")


def line(speaker, text):
    return {"speaker": speaker, "text": text}


def make_choice(
    cid,
    text,
    *,
    next_scene_id=None,
    stay_in_scene=False,
    required_flags=None,
    forbidden_flags=None,
    required_gold=0,
    required_skills=None,
    required_unlocks=None,
    required_items=None,
    consume_items=None,
    requires_dice=False,
    dice_tag=None,
    dice_outcomes=None,
    stat_changes=None,
    set_flags=None,
    remove_flags=None,
    grant_items=None,
    response_dialogue=None,
):
    c = {
        "id": cid,
        "text": text,
        "next_scene_id": next_scene_id,
        "required_flags": required_flags or [],
        "required_gold": required_gold,
        "requires_dice": requires_dice,
        "dice_tag": dice_tag,
        "dice_outcomes": dice_outcomes,
        "stat_changes": stat_changes or {},
        "set_flags": set_flags or [],
    }
    if stay_in_scene:
        c["stay_in_scene"] = True
    if forbidden_flags:
        c["forbidden_flags"] = forbidden_flags
    if required_skills:
        c["required_skills"] = required_skills
    if required_unlocks:
        c["required_unlocks"] = required_unlocks
    if required_items:
        c["required_items"] = required_items
    if consume_items:
        c["consume_items"] = consume_items
    if remove_flags:
        c["remove_flags"] = remove_flags
    if grant_items:
        c["grant_items"] = grant_items
    if response_dialogue:
        c["response_dialogue"] = response_dialogue
    return c


def outcome(text, next_scene_id, *, stats=None, set_flags=None, remove_flags=None, grant_items=None):
    o = {
        "outcome_text": text,
        "stat_changes": stats or {},
        "next_scene_id": next_scene_id,
        "set_flags": set_flags or [],
    }
    if remove_flags:
        o["remove_flags"] = remove_flags
    if grant_items:
        o["grant_items"] = grant_items
    return o


def five_band(c_fail, fail, neut, succ, c_succ):
    return {
        "1-6": c_fail,
        "7-15": fail,
        "16-25": neut,
        "26-33": succ,
        "34-36": c_succ,
    }


def append_choices(scene, new_choices, before_last=False):
    by_id = {c["id"]: c for c in new_choices}
    scene["choices"] = [c for c in scene["choices"] if c["id"] not in by_id]
    filtered = list(new_choices)
    if not filtered:
        return
    if before_last and len(scene["choices"]) >= 1:
        scene["choices"] = scene["choices"][:-1] + filtered + [scene["choices"][-1]]
    else:
        stays = [c for c in filtered if c.get("stay_in_scene")]
        exits = [c for c in filtered if not c.get("stay_in_scene")]
        cur_stays = [c for c in scene["choices"] if c.get("stay_in_scene")]
        cur_exits = [c for c in scene["choices"] if not c.get("stay_in_scene")]
        scene["choices"] = cur_stays + stays + exits + cur_exits


def patch_scene_dialogue(scenes_by_id, expansions):
    for sid, new_lines in expansions.items():
        if sid in scenes_by_id:
            scenes_by_id[sid]["dialogue"] = new_lines


def add_responses(scenes_by_id, resp_map):
    for (sid, cid), rlines in resp_map.items():
        sc = scenes_by_id.get(sid)
        if not sc:
            continue
        for c in sc["choices"]:
            if c["id"] == cid and not c.get("response_dialogue"):
                c["response_dialogue"] = rlines


# ==============================================================================
# 4. GÜN ZENGİNLEŞTİRMELERİ
# ==============================================================================
def polish_day4(data):
    s = {sc["id"]: sc for sc in data["scenes"]}

    # Önce <65 kelimelik 4. gün sahnelerini edebi dokunuşla derinleştir
    expansions = {
        "d4_s05_olu_mese": [
            line(None, "Dev bir meşe, kökünden çatlamış; yıllar önce gökten düşen bir yıldırımla ortasından yarılmış gibi duruyor. Kalın gövdenin altında, birbirine dolanmış kök yumaklarının arasında karanlık bir mağara ağzı açılıyor. İçeriden soğumuş kül, bayat ekmek ve yanık şifalı ot kokusu sızıyor; sanki biri uzun süre soluğunu burada saklamış."),
            line(None, "Girişin ıslak çamurunda iki çift ayak izi seçiliyor. Biri ince, küçük, aceleyle basılmış; diğeri senin botlarının iziyle santimi santimine aynı. Tabandaki aynı eski yırtık, aynı topuk aşınması. Ama sen bu ormana ilk kez adım attığından beri bu kovuğa hiç girmedin."),
        ],
        "d4_s08_kok_gecidi": [
            line(None, "Soluk ışık titreyip söndüğünde mağaranın dip duvarındaki kökler ağır ağır iki yana açılıyor. Yerde, küçük bir taşın altına sıkıştırılmış gerçek bir not duruyor; mürekkep değil, kurumuş kanla yazılmış sıkışık bir paragraf. 'Kuleye köprüden değil, Manastırın altındaki Arşiv'den geç. Orada kemiklerin gerçek sayısı yazıyor. Ve unutma: biz bunu daha önce de yaptık.'"),
            line(None, "Kâğıdın hemen altında, yırtık bir cepten düşmüş serçe parmağı ucu kadar beyaz bir kemik kıymığı seçiliyor. Parmak uçların uzanır uzanmaz kıymık incecik bir kül bulutuna dağılıp parmaklarının arasından kayıyor; sanki eşya bile kendi ağırlığından utanıp yok olmayı seçmiş gibi."),
        ],
        "d4_s09_kilitli_kutu": [
            line(None, "Mağaranın en dar köşesinde, toprağın içine yarı gömülü paslı bir demir sandık duruyor. Kapağı kalın bir kilitle kapatılmış; metal yılların neminden yeşilimsi bir kabuk tutmuş. Sandığın ön yüzünde bıçakla kazınmış bir çentik sırası sayılıyor: yan yana tam otuz altı küçük kesik, her biri bir parmak boğumu kadar."),
            line(None, "Elini kapağın üstüne koyduğunda içeriden hafif bir kâğıt hışırtısı ve kurumuş mühür mumu sesi geliyor. Kilidi kırıp içindekini görmek için ya elindeki aletlere ya da gözünün keskinliğine güveneceksin; dilersen hiç dokunmadan karanlığı geride bırakabilirsin."),
        ],
        "d4_s10_kurbanlar_listesi": [
            line(None, "Mağaranın en kuytu kovuğunda yere dizilmiş defterler, dibine kadar erimiş üç mum ve ucu körelmiş bir kurşun kalem duruyor. Burası yalnızca saklanılan bir sığınak değil, geceler boyu hesap tutulmuş bir çalışma köşesi. Masanın işlevini gören düz kayanın üstündeki kâğıdın başında titrek ama kararlı bir el yazısı okunuyor: 'İlk kurbanlar. Taş'ın ilk otuz altısı.'"),
            line(None, "Sayfanın alt kenarı nemden kıvrılmış, köşelerindeki parmak izleri kurumuş toprak ve isle koyulaşmış. Bu satırları yazan kişi burada günlerce aç susuz kalmış, yine de her ismi tek tek kayda geçmekten vazgeçmemiş."),
        ],
        "d4_s13_konvoya_baskin": [
            line(None, "Gece yarısını geçerken korunun uğultusu ağır bir uykuya dönüyor. Altı Kül Müridinden ikisi arabaların altında uyukluyor, ikisi meşalelerin ucunda nöbet bekliyor, ikisi de atların başını kolluyor. Komutan Hesper ateşin ötesindeki kütüğe oturmuş, elindeki listeyi hâlâ sönmek üzere olan közlerin ışığında inceliyor."),
            line(None, "Arabaların ardındaki tutsaklar zincir ses çıkarmamaya çalışarak birbirine sokulmuş; aralarındaki iki çocuk ağlamamak için dişlerini kollarına bastırıyor. Doğrudan kılıca sarılabilir, karanlıkta kilitleri tek tek yoklayabilir ya da yanındaki kozları kullanabilirsin; sabaha yalnızca birkaç saatin kaldı."),
        ],
        "d4_s14_zincirlerin_kirilmasi": [
            line(None, "Sabahın ilk gri ışığı yaprakların arasından sızarken kafile dağılmış, zincirler çamurun içinde sessizliğe gömülmüş. Kurtulan tutsaklar meşelerin arasında küçük kümeler halinde soluklanıyor; kimi sessizce omuz silkeliyor, kimi bileklerindeki demir yaralarını ovuşturuyor."),
            line(None, "Çocuklardan biri elindeki kırık baklayı yere atıp yanına yaklaşıyor, tek kelime etmeden pelerininin ucuna tutunup oturuyor. Açlıktan çökmüş yanaklarına bakarken kendi çantandaki eksilen erzakları tartıyorsun; burada paylaşacağın her lokma bir hayatın yarım gününü daha kurtaracak."),
        ],
        "d4_s15_yasli_tas_ustasi": [
            line(None, "Yaşlı taş ustası sırtını kalın bir gürgen köküne vermiş, kırık kolunu bez parçalarıyla göğsüne sarmış dinleniyor. Adı Halvard; tam otuz yıl Kül Manastırı'nın siyah taşlarını yontmuş, beş yıl önce neyin harcını kardığını anlayınca kaçtığı için o günden beri aranıyormuş."),
            line("Halvard", "Beni o zincirlerden çıkardın, yabancı. Manastır taşının tozunu yıllarca soluyan adam unutmayı bilmez; sana bir kefaret borcum var. Kimi, neyi arıyorsan şimdi sor; şafak sökmeden dağılacağız."),
        ],
        "d4_s18_yoldas_ikilemi": [
            line(None, "Yeşil spor bulutu nihayet ardında kaldı. Kuru bir kaya kovuğunun önünde küçük bir ateş yakıyorsun; bu kuytuda korunun fısıltısı bile birkaç adım ötede kesiliyor. Gün boyu içine işleyen yorgunluk, omuzlarından aşağı ağır bir pelerin gibi iniyor."),
            line(None, "Ama bu ormanın asıl oyunu gece başlar: ağaçlar her yolcunun en derin sırrını çekip ateşin ortasına atar. Kimisi suskunluğa gömülür, kimisi itirafın eşiğinde kıvranır, kimisi de kendi sesiyle baş başa kalır."),
        ],
        "d4_s19b_pip_calinti": [
            line(None, "Uyku öncesi ateş küllenirken Pip'in parmaklarının çantanın kayışında kıpırdadığını görüyorsun. Hareketlendiğin an küçük hırsız taş kesiliyor; avucunda sıkı sıkı tuttuğu şey senin deri altın kesen. Alevlerin titrek ışığı yüzüne vurduğunda gözlerinde hem korku hem de küçücük bir gururun kırıntısı okunuyor."),
            line("Pip", "Çalmak... yani evet, çalıyordum ama kendim için değil. Şehirde, Kervan Kavşağı'nın arka sokaklarında küçük kız kardeşim var. Ciğerleri sönüyor, ilacı Lonca tefecilerinde; on beş altın etmezse sabaha çıkmaz."),
            line("Pip", "Beni kovarsan gıkım çıkmaz, hak ettin. Ama bil ki ömrüm boyunca ilk kez başkasının kesesine uzanırken ellerim böyle titredi."),
        ],
        "d4_s19c_marn_raporu": [
            line(None, "Marn kalın deri defterini dizlerinin üstünde kapatmış; mürekkep lekeli parmakları köşesinde duruyor. Gözlüğünü çıkarıp küçük alevlerin oynadığı közlere dalıyor; omuzlarının çöküşünden belli ki haftalardır sırtında taşıdığı bir yükü indirmeye hazırlanıyor."),
            line("Marn", "Bunlar Vael'e gönderdiğim gizli raporların kopyalarıydı. Her akşam iki satır: kaçıncı günde nerede olduğun, cebindeki taş, yüzündeki ifade. Eski borcumu silsin diye Lonca hesabına çalışıyordum."),
            line("Marn", "Ama Fısıltı Korusu'nda o zarın sesini duyunca anladım; biz bir tüccarın hesabını değil, başka birinin kaderini yazıyoruz. Artık tek harf yazmıyorum. İstersen kalırım, istersen burada ayrılırız."),
        ],
        "d4_s19d_yalniz_gece": [
            line(None, "Ateşin başında kimseler yok. Korunun uğultusu bile kesilmiş; kulağına yalnızca kendi soluk alışların ve küllerin çatlama sesi geliyor. Alevlerin karşısındaki gölgeler duvarlara çarpıp uzuyor, sonra kısalıp kendi şeklini alıyor. Karanlığın içinden konuşan ses birebir senin sesin."),
            line("Kendi Sesin", "Yedinci kez aynı ateşin başındasın. Her seferinde kimseden yardım almadan yürüdün, her seferinde kendi ağırlığının altında tek başına kırıldın. Yine aynı yoldan mı gideceksin?"),
            line(None, "Ses ne yargılıyor ne de yol gösteriyor; yalnızca yüzyıllardır cevabını bekleyen soğuk bir soru gibi ateşin üstünde asılı kalıyor."),
        ],
        "d4_s21_kokun_bedeli": [
            line(None, "Koru Bekçisi'nin düğümlü beyaz gövdesi keskin bir çatırtıyla yarılarak yavaşça dağılıyor; kuru lifler toprakla birleşirken ormanın boğucu fısıltısı da birden susuyor. Ayaklarının dibinde yalnızca kemik beyazı kökler ve nefesini tutmuş ağır bir sessizlik kalıyor."),
            line(None, "Kök yığınının tam kalbinde ince, zümrüt yeşili bir damar hâlâ nabız gibi atıyor; Bekçi'nin özü damla damla dışarı sızıyor. Çatlaktan yükselen keskin reçine ve taze yağmur kokusu yaralarını bile sızlatıyor."),
        ],
        "d4_s22_koru_biter": [
            line(None, "Ağaç gövdeleri bir bir seyrekleşiyor, birbirine kenetlenmiş kalın dallar başının üstünden çekiliyor. Yaprak perdesi aralandıkça yukarıdaki gökyüzü kendini gösteriyor: kurşuni, soğuk, yıldızsız ama sonunda açık bir kubbe. Saatlerdir ilk kez göğsüne isli değil, serin bir dağ havası doluyor."),
            line(None, "Korunun zehirli fısıltısı arkandaki karanlık ağaçların arasında kalıyor. Önünde ise çıplak, keskin kayalardan oluşan dik bir yamaç yükseliyor; tepede gökyüzünü yaran karanlık siluet gittikçe yaklaşıyor."),
        ],
        "d4_s22b_ucurum_gecidi": [
            line(None, "Yamacın ilk kıvrımı derin, rüzgârlı bir uçurumla kesiliyor. Önünde on adım genişliğinde karanlık bir yarık, dibinde ise kayalara çarparak köpüren azgın nehrin sesi var. Karşı kıyının sivri taşlarına eski bir ip köprü gerilmiş; halatların yarısı nemden çürümüş, basamak tahtaları kırağı tutmuş."),
            line(None, "Geri dönmek Fısıltı Korusu'nun ağzına yeniden yürümek demek. Dağ rüzgârı ip köprüyü beşik gibi salladıkça halatların gıcırtısı kulaklarında eski bir yankıya dönüşüyor: 'Yedinci kez aynı eşikte...'"),
        ],
        "d4_s23_elden_veda": [
            line(None, "Yamacın eteğindeki son bodur çalının dibinden yavaş, tek telli bir ezgi yükseliyor. Kör Ozan Elden düz bir kayanın üstüne oturmuş, rüzgâra karşı lavtasını kucağında tutuyor. Korudan senin önünden nasıl geçip buraya vardığını sormuyorsun bile; bazı insanlar yolun kendisidir."),
            line("Elden", "Son şarkımı vedaya sakladım, yolcu. İyi dinle: Manastır'ın gözetimi altındaki bir rahibe yedi yıldır tek bir kayıp isim için nefes alıyor. O ismi doğru yerde söylersen, taşa kesmiş kalpleri bile çözersin."),
        ],
        "d4_s24_manastirin_golgesi": [
            line(None, "Sarp bir sırtı tırmandığında rüzgâr yüzüne kül kokusu taşıyor. Kayalıkların tam tepesinde, kara taşlardan örülmüş sivri kuleleriyle Kül Manastırı gökyüzünü bıçak gibi kesiyor. Kemik ocaklarından yükselen koyu duman, dağ fırtınasında bile eğilmeden dimdik göğe uzanıyor."),
            line(None, "Hemen aşağıdaki kıvrımlı patikada kül rengi pelerinlere bürünmüş silahlı bir mürit devriyesi ilerliyor. Şimdilik senin gölgeni fark etmediler; ama kayaların arasından geçeceğin her adımın sesi aşağıya yankılanabilir."),
        ],
        "d4_s24b_devriye_pusu": [
            line(None, "Kaya çukurundan çıkacağın sırada dağ rüzgârı birden yön değiştirip kokunu ve ayak sesini aşağı sürüklüyor. Üç Kül Müridi kayaların gölgesinden bir anda doğrulup yamacın iki yanını tutuyor; kül rengi pelerinlerinin altından kemik kabzalı kılıçlarını çekiyorlar."),
            line("Mürit", "Dur bakalım, yolcu! Başrahip'in izni olmadan bu yamaca yalnız rüzgâr çıkar. Ya adını ve kefaretini söyle ya da taşların arasında diz çök."),
            line(None, "Avucundaki Kader Zarı soğuğa inat kor gibi ısınıyor; üç siluetin arasından sıyrılmak için yalnızca birkaç saniyen var."),
        ],
        "d4_s25_dag_gecidi_yolu": [
            line(None, "Patika ince bir kar çizgisine ulaşıyor. İki yanındaki siyah kayalıklar sert rüzgârı uğultulu bir boruya çevirmiş; donmuş toprak her adımda botlarının altında kayıyor. Dağın bu yüksekliğinde su ya kayalarda donmuş ya da acı külle kirlenmiş; kuruyan boğazın her nefeste sızlıyor."),
            line(None, "Rüzgârdan korunaklı bir kaya kovuğunun içinde eski bir konaklamanın izleri kalmış: kararmış odun parçaları, yırtık bir yün battaniye ve taşa tebeşirle çizilmiş küçük bir yön oku. Ok dosdoğru yukarı, geçidin ağzına işaret ediyor."),
        ],
        "d4_s26_gun4_sonu": [
            line(None, "Rüzgârı kesen alçak bir kaya çıkıntısının altında küçük, dumanı az bir kamp ateşi yakıyorsun. Başının üstünde bulutların yuttuğu yıldızsız bir gökyüzü, karşı yamaçta ise Kül Manastırı'nın bacalarından vuran kızıl alev yansımaları parlıyor."),
            line(None, "Korunun boğucu fısıltısı nihayet susmuş olsa da avucundaki Kader Zarı durulmuyor; kalp atışı gibi düzenli, yavaş ve güçlü bir ritimle ısınıyor, sanki surların içindeki başka birinin nabzına uyum sağlıyor."),
            line("Kendi Sesin", "Dördüncü gün sona erdi. Fısıltı Korusu'nu aştın ama asıl sınav yarın siyah taşların ardında başlıyor. Manastır senin ayak seslerini şimdiden bekliyor."),
        ],
    }
    patch_scene_dialogue(s, expansions)

    # d4_s19d_savun stat_changes {'hunger': -2} hatasını temizle -> her profil mantıklı seçim yapabilsin
    for c in s["d4_s19_darya_eski_birlik"]["choices"]:
        if c["id"] == "c19d_savun":
            c["stat_changes"] = {}

    # d4_s06'ya maske catch-up + d4_s09'a Gölge Keskin Göz + d4_s13'e Yoldaşlı alternatif çıkışlar + yoldaş yorumları
    append_choices(
        s["d4_s06_miranin_esyalari"],
        [
            make_choice(
                "c06_maske_kalibi",
                "Yaprak yatağın altındaki gevşek taşı kaldır; gizlenen kalıba bak.",
                next_scene_id="d4_s06_miranin_esyalari",
                stay_in_scene=True,
                forbidden_flags=["kule_maskesi_bulundu"],
                stat_changes={"hunger": -3},
                set_flags=["kule_maskesi_bulundu", "maske_koruda_tamamlandi"],
                response_dialogue=[
                    line(None, "Taşın altından bezle sarılmış, ikiye kırılıp kille yeniden yapıştırılmış küçük bir Taş Maske çıkıyor; çizgileri tıpkı kulenin duvarındaki yüzler gibi."),
                    line(None, "Onu pelerininin iç cebine yerleştiriyorsun. Soğuk yüzeyi parmaklarına dokunduğunda uzaklarda bir yerde hafif bir çan sesi duyulur gibi oluyor."),
                ],
            )
        ],
    )

    append_choices(
        s["d4_s09_kilitli_kutu"],
        [
            make_choice(
                "c09_keskin_goz",
                "Kilidin çentiklerindeki ince tuzak telini gör ve mekanizmayı aç.",
                next_scene_id="d4_s10_kurbanlar_listesi",
                required_skills=["golge_keskin_goz"],
                set_flags=["kutu_acildi", "kutu_keskin_goz"],
                stat_changes={"fate_tokens": 1},
                response_dialogue=[
                    line(None, "Otuz altıncı çentiğin içine gizlenmiş ince bakır yayı hiç zorlanmadan fark ediyorsun. Parmağın yayı kenara bastırırken kilit tek bir tık sesiyle boşalıyor."),
                    line(None, "Sandığın kapağını kaldırdığında içindeki katlanmış listeyi zarar görmeden çıkarıyorsun; elindeki beceri zar atmadan kazandırıyor."),
                ],
            )
        ],
        before_last=True,
    )

    append_choices(
        s["d4_s13_konvoya_baskin"],
        [
            make_choice(
                "c13_darya_baskin",
                "Darya'ya işaret ver; iki yanından nöbetçilerin kalkanlarını düşürün.",
                next_scene_id="d4_s14_zincirlerin_kirilmasi",
                required_flags=["yoldas_darya"],
                stat_changes={"health": -3},
                set_flags=["darya_konvoy_kurtardi", "merhamet_6"],
                response_dialogue=[
                    line("Darya", "Sağdaki benim, komutanı sen oyala. Eski birliğimin düzeninden bile zayıflar."),
                    line(None, "İki nöbetçi daha kılıçlarına uzanamadan dizlerinin üstüne çöküyor; Hesper gecenin içinde izini kaybederken tutsakların zincirleri kırılıyor."),
                ],
            ),
            make_choice(
                "c13_pip_kilit",
                "Pip'i gölgelerin arasından gönder; nöbetçiler dönmeden kilitleri açtır.",
                next_scene_id="d4_s14_zincirlerin_kirilmasi",
                required_flags=["yoldas_pip"],
                set_flags=["pip_zincir_acti", "merhamet_6"],
                response_dialogue=[
                    line("Pip", "Altı paslı kilit mi? Gözüm kapalı bile açarım, yeter ki meşaleyi gölgeleyin."),
                    line(None, "Pip ince teliyle demirleri tek tek susturuyor; sabaha doğru tutsakların tamamı tek bir ok bile atılmadan ağaçların ardına süzülüyor."),
                ],
            ),
            make_choice(
                "c13_marn_sahte_belge",
                "Marn'ın yazdığı sahte Lonca sevk belgesini Hesper'e sun.",
                next_scene_id="d4_s14_zincirlerin_kirilmasi",
                required_flags=["yoldas_marn"],
                set_flags=["marn_belge_duzenledi", "merhamet_6"],
                response_dialogue=[
                    line("Marn", "Kül rengi mürekkep ve Lonca mühür kalıbı her zaman işe yarar; bırak resmi dille konuşayım."),
                    line(None, "Hesper belgenin altındaki sayılara kaşlarını çatıp tutsak devrini kabul etmek zorunda kalıyor; kafile karanlıkta dağılıyor."),
                ],
            ),
        ],
        before_last=True,
    )

    # 4. Gün ek yoldaş tepkileri (stay_in_scene)
    append_choices(
        s["d4_s03_koru_rehberi"],
        [
            make_choice(
                "c03_darya_elden",
                "Darya'ya kör ozanı süzmesini söyle.",
                next_scene_id="d4_s03_koru_rehberi",
                stay_in_scene=True,
                required_flags=["yoldas_darya"],
                forbidden_flags=["darya_elden_yorumu"],
                set_flags=["darya_elden_yorumu"],
                response_dialogue=[
                    line("Darya", "Silahı yok, zırhı yok ama sırtını duvara bile vermemiş. Bu ormandan hiç korkmuyor; beni asıl ürküten bu."),
                    line("Elden", "Korkulacak bir şey kalmadığında insan ağaca bile yaslanmaz, asker."),
                ],
            ),
            make_choice(
                "c03_pip_elden",
                "Pip'in omuz başından ozanın lavtasına bak.",
                next_scene_id="d4_s03_koru_rehberi",
                stay_in_scene=True,
                required_flags=["yoldas_pip"],
                forbidden_flags=["pip_elden_yorumu"],
                set_flags=["pip_elden_yorumu"],
                response_dialogue=[
                    line("Pip", "Lavtanın köprüsü gerçekten kemikten yapılmış. Ben bile bunu çalmaya kalkmazdım, sesi uğursuz."),
                    line("Elden", "Çalsan da aynı şarkıyı verirdi küçük hırsız; yalnızca kendi özlediğin sesi."),
                ],
            ),
            make_choice(
                "c03_marn_elden",
                "Marn'ın not defterini Elden'in sözleriyle karşılaştır.",
                next_scene_id="d4_s03_koru_rehberi",
                stay_in_scene=True,
                required_flags=["yoldas_marn"],
                forbidden_flags=["marn_elden_yorumu"],
                set_flags=["marn_elden_yorumu"],
                response_dialogue=[
                    line("Marn", "Lonca kayıtlarında 'Elden' diye bir ozan yok. Ya isimleri bizden eski ya da koru gerçekten zamanı yutuyor."),
                    line(None, "Elden hafifçe başını sallıyor, tek teli yavaşça çekip susturuyor."),
                ],
            ),
        ],
    )

    append_choices(
        s["d4_s17_spor_batagi"],
        [
            make_choice(
                "c17_darya_ceset",
                "Darya'ya yerdeki zırhlı cesedi göster.",
                next_scene_id="d4_s17_spor_batagi",
                stay_in_scene=True,
                required_flags=["yoldas_darya"],
                forbidden_flags=["darya_spor_gordu"],
                set_flags=["darya_spor_gordu"],
                response_dialogue=[
                    line("Darya", "Bu zırhın kesikleri... Seninle aynı boyda, aynı çentikler. Orman aklımızla oynamıyor, değil mi?"),
                    line(None, "Darya gözlerini cesetten ayırmadan kılıcının kabzasını daha sıkı kavrıyor."),
                ],
            ),
            make_choice(
                "c17_pip_ceset",
                "Pip'in bezini yüzüne sıkıca bağlamasına yardım et.",
                next_scene_id="d4_s17_spor_batagi",
                stay_in_scene=True,
                required_flags=["yoldas_pip"],
                forbidden_flags=["pip_spor_gordu"],
                set_flags=["pip_spor_gordu"],
                response_dialogue=[
                    line("Pip", "Yeşil toz boğazımı yakıyor. Şu çamurdaki botlara bakma, hadi hızlı geçelim şuradan."),
                    line(None, "Pip ıslak atkıyı burnuna bastırıp spor bulutunun arasından sana yol göstermeye çalışıyor."),
                ],
            ),
            make_choice(
                "c17_marn_ceset",
                "Marn'ın sporları not etmesini izle.",
                next_scene_id="d4_s17_spor_batagi",
                stay_in_scene=True,
                required_flags=["yoldas_marn"],
                forbidden_flags=["marn_spor_gordu"],
                set_flags=["marn_spor_gordu"],
                response_dialogue=[
                    line("Marn", "Sporlar kurbanların kemik tozundan besleniyor. Yerdeki beden senden öncekinin ta kendisi; döngü burada iz bırakmış."),
                    line(None, "Marn titreyen elini bezle örtüp sayfa kenarına aceleyle birkaç işaret koyuyor."),
                ],
            ),
        ],
    )

    append_choices(
        s["d4_s24_manastirin_golgesi"],
        [
            make_choice(
                "c24_yoldas_gozlem",
                "Yoldaşına aşağıda devriye gezen müritlerin sayısını saydır.",
                next_scene_id="d4_s24_manastirin_golgesi",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "manastir_devriyesi_sayildi"],
                set_flags=["manastir_devriyesi_sayildi"],
                stat_changes={"health": 2},
                response_dialogue=[
                    line(None, "Yanında yürüyen gölge sırtını kayaya yaslayıp aşağıdaki meşalelerin aralıklarını ölçüyor."),
                    line(None, "Üçer kişilik nöbet halkalarını çıkardığınızda soluklanıp sırtındaki gerginliği biraz olsun atıyorsun."),
                ],
            ),
        ],
    )

    # 4. Gün zarsız ilerleyen seçimlere response_dialogue ekle (d4_s26/c26_dinlen HARİÇ!)
    resp4 = {
        ("d4_s01_fisilti_korusu", "c01_tilsimi_sik"): [
            line(None, "Fısıltı Tılsımı avucunda ince bir titreşimle soğuyor; ağaçların uğultusu bir anlığına da olsa zihninden çekiliyor."),
            line(None, "Seslerin çekiminden sıyrılıp patikanın nemli toprağında daha emin adımlarla yürüyorsun."),
        ],
        ("d4_s01_fisilti_korusu", "c01_ilerle"): [
            line(None, "Kadın sesinin yankısını arkanda bırakıp çamurla örtülü patikaya adım atıyorsun; dallar omuzlarına sürtünüp geçiyor."),
            line(None, "Her adımda hava biraz daha yeşile, yaprak gölgesi biraz daha ağır bir sessizliğe bürünüyor."),
        ],
        ("d4_s02_eski_kamp_izi", "c02_gunlukle_karsilastir"): [
            line(None, "Kule Günlüğü'nün son sayfasını ağaca kazınmış cümlenin yanına tutuyorsun: harflerin eğimi, 'k' çizgisinin kuyruğu birebir örtüşüyor."),
            line(None, "Soğuk bir ürperti sırtından aşağı akıyor; önceki sen bu ateşin başında oturup kendine bu uyarıyı bırakmış."),
        ],
        ("d4_s02_eski_kamp_izi", "c02_kulu_karistir"): [
            line(None, "Sopanın ucuyla ılık külleri eşelediğinde dibinde yanmış bir bez şeridi ve kırık bir kemik parçası kalıntısı seçiliyor."),
            line(None, "Kampı kuran kişi karanlıkta bile iz bırakmamak için her şeyi yakıp aceleyle ormanın derinine yürümüş."),
        ],
        ("d4_s02_eski_kamp_izi", "c02_gec"): [
            line(None, "Ağaçtaki oyuğa sırtını dönüp patikanın yeni kıvrımına giriyorsun; bazı soruları taşımak şimdilik fazla ağır."),
            line(None, "Birkaç yüz adım sonra dalların arasından ince, tek telli bir çalgı sesi sızmaya başlıyor."),
        ],
        ("d4_s03_koru_rehberi", "c03_devam"): [
            line("Elden", "Önünde iki yol durur, yolcu. Ama ikisi de korunun ağzına çıktığında aynı bedeli sormuş olacak."),
            line(None, "Kör ozanın bezli gözleri ardından ayrılırken toprak patika iki dar kola bölünüyor."),
        ],
        ("d4_s04_hafiza_ayrimi", "c04_kok_siginagi"): [
            line(None, "Sağdaki loş kök geçidine doğru adımlarını sıklaştırıyorsun; ıslak yosunlar botlarının altında eziliyor."),
            line(None, "Toprağın derinlerinden gelen nemli koku seni yarılmış dev bir meşenin önüne çıkarıyor."),
        ],
        ("d4_s04_hafiza_ayrimi", "c04_konvoy"): [
            line(None, "Sol patikadaki derin tekerlek oyuklarını ve sürüklenen demir izlerini takip etmeye karar veriyorsun."),
            line(None, "Ağaç gölgeleri sıklaşırken uzaktan iniltilerle karışan zincir tıkırtıları duyulmaya başlıyor."),
        ],
        ("d4_s05_olu_mese", "c05_gir"): [
            line(None, "Yarılmış meşe köklerinin altından eğilerek içeri süzülüyorsun; serin karanlık yüzüne vuruyor."),
            line(None, "Girişin dar eşiği birkaç adım ötede küllerin ve eski haritaların durduğu oyuğa açılıyor."),
        ],
        ("d4_s06_miranin_esyalari", "c06_devam"): [
            line(None, "Mağaranın serin duvarını yoklayarak arka tarafa doğru ilerliyorsun; hava gitgide yeşil bir ışığa boyanıyor."),
            line(None, "Köklerin ötesinde biri bekliyormuş gibi hafif bir soluk sesi yankılanıyor."),
        ],
        ("d4_s07_miranin_suretinde", "c07_maske_boz"): [
            line(None, "Taş Maske'yi gölgesiz figürün önüne kaldırdığında yeşil ışık bir anda çatlayıp duman gibi dağılıyor."),
            line("Mira", "Demek yüzümü hâlâ saklıyorsun... Öyleyse gerçeği köklerin ardında kendin gör."),
        ],
        ("d4_s07_miranin_suretinde", "c07_tilsim_boz"): [
            line(None, "Fısıltı Tılsımı'nın soğuk metali sanrının etrafındaki yeşil sisi bir rüzgâr gibi yutup söndürüyor."),
            line(None, "Gölgesiz yüz acı bir tebessümle sönüyor; geride yalnızca kök kapısı kalıyor."),
        ],
        ("d4_s07_miranin_suretinde", "c07_run_boz"): [
            line(None, "Rünlerin keskin anlamını sesli okuduğunda mağaranın duvarları yankıyla titriyor; sahte suret kırılan buz gibi dağılıyor."),
            line(None, "Karanlık geri çekilirken önündeki kök perdesi iki yana açılıyor."),
        ],
        ("d4_s07_miranin_suretinde", "c07_zari_uzat"): [
            line(None, "Avucunu açtığın an zar buz gibi ağırlaşıyor; sanrının parmakları zardan yalnızca bir karış ötede siyah duman olup savruluyor."),
            line(None, "Göğsünde ince bir sancıyla geriye sendeliyorsun; zar seni bırakmaya razı değil."),
        ],
        ("d4_s08_kok_gecidi", "c08_kutuya_git"): [
            line(None, "Mira'nın kanla yazdığı satırları aklına kazıyıp kök geçidinin en dibindeki dar kovuğa yürüyorsun."),
            line(None, "Karanlığın ortasında paslı demirden eski bir sandık seçiliyor."),
        ],
        ("d4_s09_kilitli_kutu", "c09_maymuncuk"): [
            line(None, "Maymuncuk Yadigârı'nın ince ucu kabuk bağlamış dişlilerin arasında yumuşacık dönüyor; kilit ses çıkarmadan açılıyor."),
            line(None, "İçindeki sararmış kâğıt tomarını dikkatle alıp kovuğun çalışma köşesine geçiyorsun."),
        ],
        ("d4_s09_kilitli_kutu", "c09_birak"): [
            line(None, "Paslı sandığa daha fazla dokunmadan yanından geçip mağaranın arka çıkıntısına yürüyorsun."),
            line(None, "Kilitli kapağın içinde kalan hışırtı arkandan uzun süre kulaklarında çınlıyor."),
        ],
        ("d4_s10_kurbanlar_listesi", "c10_cik"): [
            line(None, "Karanlık sığınaktan çıkıp yeniden nemli orman havasına adım atıyorsun; yüzüne yeşil sisin ilk dalgası çarpıyor."),
            line(None, "Patika kısa sürede ağaçların derinleştiği boğucu bir bataklık düzlüğüne bağlanıyor."),
        ],
        ("d4_s11_konvoy_izi", "c11_izle"): [
            line(None, "Ağaç gövdelerinin gölgesinden ayrılmadan kafileyi sessizce adım adım takip ediyorsun."),
            line(None, "İlerideki açıklıkta meşalelerin yakıldığı ve arabaların çember haline çekildiği görülüyor."),
        ],
        ("d4_s12_konvoy_kampi", "c12_plan_yap"): [
            line(None, "Çalıların ardında diz çöküp nöbet değişim saatlerini ve zincirlerin düğüm yerlerini zihnine kazıyorsun."),
            line(None, "Ateşler yavaş yavaş közlenirken gece yarısı hamlesi için yerini alıyorsun."),
        ],
        ("d4_s13_konvoya_baskin", "c13_maymuncuk"): [
            line(None, "Maymuncuk Yadigârı karanlıkta ses çıkarmadan dönüyor; tutsakların bilek kelepçeleri bir bir açılıyor."),
            line(None, "Hesper ve adamları ne olduğunu anlayamadan kurtulanlar ormanın karanlığına dağılıyor."),
        ],
        ("d4_s13_konvoya_baskin", "c13_lonca_muhru"): [
            line(None, "Lonca'nın gümüş mührünü meşale ışığına tuttuğunda Hesper yüzünü ekşitse de Vael'le çatışmayı göze alamıyor."),
            line(None, "Tutsak kafile kağıt üzerinde devralınıp karanlık ağaçların arasına salınıveriyor."),
        ],
        ("d4_s13_konvoya_baskin", "c13_geri_cekil"): [
            line(None, "Zincir seslerini ve çocukların fısıltılarını arkanda bırakıp sessizce çamurların arasına çekiliyorsun."),
            line(None, "Bataklığa doğru yürürken geride kalan meşale dumanı vicdanın gibi peşini bırakmıyor."),
        ],
        ("d4_s14_zincirlerin_kirilmasi", "c14_tas_ustasina_git"): [
            line(None, "Kurtulanların arasında en yaşlı olanı, kırık kolunu göğsüne sarmış şekilde gürgen dibinde bekliyor."),
            line(None, "Yanına çömeldiğinde adam keskin bakışlarını yavaşça yüzüne kaldırıyor."),
        ],
        ("d4_s15_yasli_tas_ustasi", "c15_devam"): [
            line("Halvard", "Yolun açık olsun evlat. Bu ormanın içi de dışı gibi soğuk, ama sen gözünü karartma."),
            line(None, "Yaşlı ustayla baş selamı verip gecenin dinlenecek kuytusuna doğru yürüyorsun."),
        ],
        ("d4_s16_konvoyun_son_gecesi", "c16_harita_al"): [
            line(None, "Halvard'ın ince çizimlerle doldurduğu haritayı katlayıp ceketinin iç cebine yerleştiriyorsun."),
            line(None, "Sabahın ağır sisi bataklığa inerken nihayet yeniden yola koyuluyorsun."),
        ],
        ("d4_s17_spor_batagi", "c17_bez_kapat"): [
            line(None, "Serin suyla ıslattığın bez nefesini acı sporlardan koruyor; gözlerin yansa da ciğerlerin dolmadan bataklığı geçiyorsun."),
            line(None, "Kendi zırhını taşıyan o eski cesedi ardında bırakırken adımların hızlanıyor."),
        ],
        ("d4_s17_spor_batagi", "c17_mira_kestirmesi"): [
            line(None, "Mira'nın haritasına çizdiği ince taş sırtı yeşil dumanın üstünde kalıyor; neredeyse hiç spor solumadan düzlüğü aşıyorsun."),
            line(None, "Yıllar önce aynı yolu çizen elin seni bir kez daha kurtardığını biliyorsun."),
        ],
        ("d4_s17_spor_batagi", "c17_halvard_patikasi"): [
            line(None, "Halvard'ın taş ustası gözüyle işaretlediği kuru kaya şeridi çamurun içinden güvenli bir yol çıkarıyor."),
            line(None, "Zehirli sis aşağıda kıvranırken sen kuytu açıklığa ulaşıyorsun."),
        ],
        ("d4_s18_yoldas_ikilemi", "c18_darya"): [
            line(None, "Ateşin ötesinde kemer tokasını parmaklarında çeviren Darya'nın yanına oturuyorsun; alevler aranızdaki sessizliği bölüyor."),
            line("Darya", "Söyleyeceklerim var, dinleyeceksen şimdi konuşalım."),
        ],
        ("d4_s18_yoldas_ikilemi", "c18_pip"): [
            line(None, "Çantana eğilen küçük gölgenin bileğinden yumuşak ama kesin bir hareketle yakalıyorsun."),
            line(None, "Pip alev ışığında gözlerini kaçırıyor; kesen avucunun içinde titriyor."),
        ],
        ("d4_s18_yoldas_ikilemi", "c18_marn"): [
            line(None, "Ateşin yanına yaklaştığında Marn kalın deri defterini yavaşça kapatıp sana doğru dönüyor."),
            line("Marn", "Bunu benden duyman daha doğru olur; daha fazla saklayamayacağım."),
        ],
        ("d4_s18_yoldas_ikilemi", "c18_yalniz"): [
            line(None, "Ateşin tek başına karşısında kalıp alevlerin yükselişini izliyorsun; korunun uğultusu bir iç ses gibi yaklaşıyor."),
            line(None, "Kendi nefesinin arasında başkasına değil, kendine ait sözcükler şekilleniyor."),
        ],
        ("d4_s18_yoldas_ikilemi", "c18_nobet"): [
            line(None, "Kimseyi uyandırmadan sırtını kayaya yaslayıp nöbete geçiyorsun; gece ağır ama sessiz akıyor."),
            line(None, "Şafak sökmeye yakın toprağın derininden sert bir çatlama sesi yükseliyor."),
        ],
        ("d4_s19_darya_eski_birlik", "c19d_savun"): [
            line("Darya", "Kimse bana böyle bakmamıştı. O köyün külleri hâlâ üstümde, ama senin yanında temiz bir sebep var."),
            line(None, "Darya kemerini yeniden kuşanıp ateşin başına geçiyor; o gece gözleri ilk kez sakin."),
        ],
        ("d4_s19_darya_eski_birlik", "c19d_yargila"): [
            line("Darya", "Haklısın. Hesabı kapanmamış bir kılıçla kimsenin arkasını kollayamam."),
            line(None, "Darya eşyalarını sırtlanıp şafak sökmeden karanlığın içinde kayboluyor; ateşte yalnızca tek başına kalıyorsun."),
        ],
        ("d4_s19b_pip_calinti", "c19p_altin_paylas"): [
            line("Pip", "On beş altın... Gerçekten mi? Beni satmadın mı? Öyleyse Kule'nin en sıkı kapısını bile senin için açacağım, söz!"),
            line(None, "Pip paraları gömleğinin içine dikerken yüzündeki korku yerini sarsılmaz bir sadakate bırakıyor."),
        ],
        ("d4_s19b_pip_calinti", "c19p_affet"): [
            line("Pip", "Altını vermesen de elimi kesmedin... Seni unutmayacağım yolcu."),
            line(None, "Keseni geri alıyorsun; Pip başını eğip ateşin öte yanına çekiliyor, arada sırada yine suçlu gözlerle sana bakıyor."),
        ],
        ("d4_s19b_pip_calinti", "c19p_kov"): [
            line("Pip", "Peki. Zaten yalnız yürümeye alışkınım; sen de kendi şansını koru."),
            line(None, "Pip keseni ayaklarının dibine fırlatıp ağaç gölgelerinin arasına koşarak uzaklaşıyor."),
        ],
        ("d4_s19c_marn_raporu", "c19m_guven"): [
            line("Marn", "Küllerin arasında kalıyor işte. Bundan sonra kimsenin değil, senin gerçeğinin tanığıyım."),
            line(None, "Sayfalar alev alırken aranızdaki gergin duvar yıkılıyor; şafakta ikiniz de daha hafifsiniz."),
        ],
        ("d4_s19c_marn_raporu", "c19m_ayrilik"): [
            line("Marn", "Doğru karar. İhanetin gölgesini sırtında taşıman gerekmez."),
            line(None, "Marn defterini çantasına koyup sessizce doğu patikasına doğru uzaklaşıyor."),
        ],
        ("d4_s19d_yalniz_gece", "c19y_cevap"): [
            line("Kendi Sesin", "O zaman bu kez düşerken elini uzatmayı da unutma."),
            line(None, "Ses gecenin içinde dağılıyor; avucundaki Kader Zarı her zamankinden biraz daha parlak ısınıyor."),
        ],
        ("d4_s19d_yalniz_gece", "c19y_run"): [
            line(None, "Havada titreşen yankıyı İrfan rünleriyle okuyorsun: bu ses bir tehdit değil, kendi yedi döngünün birikmiş ağırlığı."),
            line(None, "Rünleri söndürdüğünde alev yeniden duruluyor; şafağa kadar zihnin berraklaşıyor."),
        ],
        ("d4_s20_kemik_kokleri", "c20_yoldasin_ipi"): [
            line(None, "Bekçi'nin kemik dalları üzerinize kapanırken yoldaşının fırlattığı halat beline sarılıyor ve seni köklerin arasından çekip çıkarıyor."),
            line(None, "Tek başına değil, güvenle bağlandığın bir elin gücüyle canavarın ölü gövdesini yarıp geçiyorsunuz."),
        ],
        ("d4_s21_kokun_bedeli", "c21_kok_ozu"): [
            line(None, "Cam şişenin ağzını parlak yeşil damara dayıyorsun; koyu, reçineli öz ağır ağır içini dolduruyor."),
            line(None, "Şişeyi kapattığın an kemik kökler son bir kez sarsılıp tamamen çöküyor."),
        ],
        ("d4_s21_kokun_bedeli", "c21_ilerle"): [
            line(None, "Beyaz kök enkazının üstünden atlayıp yeniden patikaya basıyorsun; orman artık seni tutamıyor."),
            line(None, "Ağaç gövdeleri birer birer arkada kalırken önünden serin dağ rüzgârı esmeye başlıyor."),
        ],
        ("d4_s22_koru_biter", "c22_ilerle"): [
            line(None, "Son ağaçların gölgesinden tamamen çıkıp çıplak kaya yamacına tırmanıyorsun."),
            line(None, "Biraz ileride zemin birden yarılıyor ve rüzgârda sallanan çürük bir ip köprü önüne çıkıyor."),
        ],
        ("d4_s23_elden_veda", "c23_veda"): [
            line("Elden", "Şarkının son notasını unutma, yolcu. Taş kalpleri çözecek isim artık senin dilinde."),
            line(None, "Kör ozan tek telini son kez çalarken yamacın taş basamaklarından yukarı doğru tırmanıyorsun."),
        ],
        ("d4_s24_manastirin_golgesi", "c24_ilerle"): [
            line(None, "Gövdeni siyah kayalara yaslayarak geçit ağzına süzülmeye çalışıyorsun; ama dağ rüzgârı pelerinini savuruyor."),
            line(None, "Aşağıdaki devriyenin başı tam bulunduğun çıkıntıya doğru dönüyor."),
        ],
        ("d4_s25_dag_gecidi_yolu", "c25_battaniye"): [
            line(None, "Kaba yün battaniyeyi omuzlarına sarıp donmuş geçit yoluna devam ediyorsun; soğuk yine de kemiklerine işliyor."),
            line(None, "Bir saatlik tırmanışın ardından geceyi geçirebileceğin kuytu bir kaya oyuğu buluyorsun."),
        ],
        ("d4_s25_dag_gecidi_yolu", "c25_yuru"): [
            line(None, "İnce giysilerinle buz gibi rüzgâra direnerek adımlarını sıklaştırıyorsun; nefesin ağzında donuyor."),
            line(None, "Karanlık çökerken nihayet rüzgârdan gizlenen alçak bir kamp çukuruna varıyorsun."),
        ],
        ("d4_s26_gun4_sonu", "c26_zari_dinle"): [
            line(None, "Gözlerini kapatıp avucundaki taşın düzenli vuruşuna kulak veriyorsun: yavaş, inatçı, tıpkı Mira'nın kalbi gibi."),
            line(None, "Gece sabaha dönerken şafakla birlikte Kül Manastırı'nın yamacı hemen üstünde beliriyor."),
        ],
        ("d4_s26_gun4_sonu", "c26_hazirlik"): [
            line(None, "Kemerlerini sıkıyor, silahını ve çantanı son kez kontrol edip közlerin başında tetikte sabahlıyorsun."),
            line(None, "İlk ışıklar düştüğünde sırtın ağrısa da aklın yarının planı için tamamen uyanık."),
        ],
    }
    add_responses(s, resp4)


# ==============================================================================
# 5. GÜN ZENGİNLEŞTİRMELERİ
# ==============================================================================
def polish_day5(data):
    s = {sc["id"]: sc for sc in data["scenes"]}

    expansions = {
        "d5_s01_kul_yamaci": [
            line(None, "Sabah ayazı siyah kayalıkların üstünde bıçak gibi eserken dağ yamacının bir kovuğunda derme çatma bir tente ve katır arabası görüyorsun. Kaçakçı Dağar, ateşsiz bir gaz lambasının yanında oturmuş, deri keselerini sayıyor; kül kaplı sakalı rüzgârda titriyor."),
            line("Dağar", "Buraya kadar gelmişsen geri dönmeye niyetin yok demektir, yolcu. Başrahip'in surlarının önünde iş görecek malı son kez burada bulursun. İstersen tezgâha bak, istersen nefesini tutup tırman."),
            line("Kendi Sesin", "Beşinci gün. Yukarıda seni bekleyen taş duvarlar hem Sevra'yı hem de Drakmor'un saklanan hafızasını tutuyor."),
        ],
        "d5_s02_manastir_gozlem": [
            line(None, "Yüksek bir kaya sırtının ardına gizlenip tepedeki Kül Manastırı'na bakıyorsun. Siyah kesme taşlardan yükselen ağır duvarların damlarından hiç dinmeyen koyu bir duman tütüyor. Gözlerin taş avluyu ve dış çevreyi tararken üç ayrı giriş noktası belirginleşiyor."),
            line(None, "İlki kemik ocağının kurum içinde kalmış bacaları, ikincisi elindeki tespihle sıraya giren hacıların ağır taş kapısı, üçüncüsü de yamacın dibindeki paslı su sarnıcı ızgarası. Her kapının ayrı bir kilidi, her yolun ayrı bir bedeli var."),
        ],
        "d5_s03_baca_girisi": [
            line(None, "Bacanın ağız kısmı kollarınla zor sığacağın kadar dar; iç duvarlar parmak kalınlığında yağlı kurum ve beyaz kemik tozuyla kaplı. Aşağıdan boğuk bir kürek sesi ve harlanan ocağın uğultusu yükseliyor."),
            line(None, "Her kürek darbesinde taş baca hafifçe sarsılıp üstüne ince kurum döküyor. Elindeki Kül Pelerini'yle karanlığa karışabilir, gözcü bakışlarınla güvenli çıkıntıyı seçebilir ya da kör karanlıkta tırmanmayı deneyebilirsin."),
        ],
        "d5_s04_hacilar_kapisi": [
            line(None, "Başları örtülü hacılar kemik tespihlerini sessizce çekerek tek sıra halinde taş kemerin altına doğru ilerliyor. Kapının iki yanında dikilen zırhlı mürit nöbetçileri her gelenin bileğini, tespihini ve yüz ifadesini tek tek inceliyor."),
            line(None, "Konuşan yok; yalnızca taş döşemeye sürtünen çarıkların hışırtısı ve rüzgârın uğultusu duyuluyor. Elindeki bir tespih parçasıyla ya da Lonca mührüyle sıraya karışabilir, ya da soğukkanlı bir hacı rolüne bürünebilirsin."),
        ],
        "d5_s05_sarnic_girisi": [
            line(None, "Yamacın gölgesinde yosunlu bir kaya oyuğunun içinde eski su sarnıcının demir ızgarası gizleniyor. Altında kapkara, buz gibi bir su birikintisi duruyor; suyun derinlerinden çürümüş mantar ve eski kireç kokusu vuruyor."),
            line(None, "Paslı kilit yıllardır el değmemiş gibi görünse de dili hâlâ sağlam. Kefe mührünü bastırabilir, maymuncukla şansını deneyebilir ya da tüm omuz gücünle demiri zorlayabilirsin."),
        ],
        "d5_s06_manastir_avlusu": [
            line(None, "Avlu kül rengi geniş taşlarla döşenmiş; tam ortasındaki kuru çeşmenin kenarında sıra sıra dizilmiş müritler aynı ritimle dudaklarını kıpırdatıyor. Ama yakından baktığında yüzlerinde iman ateşinden çok uzun bir açlığın ve korkunun donmuş gölgesi seçiliyor."),
            line(None, "Duvar dibindeki sütunların ardında zayıf kadınlar ve öksürükleri taş duvarlarda yankılanan küçük çocuklar var. Yaşlı rahip Tamsin elindeki kepçeyi kovaya bırakıp alçak sesle sana yaklaşıyor."),
            line("Rahip Tamsin", "Burada kimse gönlünden diz çökmez, yolcu. Çoğumuzun borcu var ya da vebadan kaçtık. Yarın ben de burada olmayacağım; acele et ve kimseye görünmeden işini gör."),
        ],
        "d5_s07_revir": [
            line(None, "Alçak tavanlı revir koğuşu nemli saman ve kaynatılmış pelin otu kokuyor. Sivil mültecilerle yaralı müritler aynı dar şiltelerde yan yana yatıyor; mum ışığı duvarlardaki rutubet lekelerini titrek gölgelere çeviriyor."),
            line(None, "Şifacı Yelda uykusuzluktan kızarmış gözleriyle bir hastadan öbürüne geçiyor, kurumuş otları havanda dövüp sargılara bastırıyor. Kapı eşiğinde durduğunu fark edince başını kaldırıp sesleniyor."),
            line("Yelda", "Açlık ve veba bu koğuşta rütbe tanımıyor. Benim elimde sana verecek ilaç yok; ama yanında bir parça merhamet taşıyorsan burada bekleyen çok çocuk var."),
        ],
        "d5_s08_vesk_bulusmasi": [
            line(None, "Avludan yan koridora saptığında kemerli bir sütunun gölgesinde bekleyen siluet seni durduruyor. Boynunda kırık bir terazi zinciri, elinde sönmüş fener: Vesk. Yüzü Bataklık ve Şehir'de gördüğünden çok daha çökmüş."),
            line("Vesk", "Ormandan daha önce senin gözlerinle yürüyen biri geçmişti, demiştim ya. Sevra'ya tek kelime etmedim; Başrahip'in emrini sorgulayanın sonu ocağın külüdür."),
            line("Vesk", "Arşiv'in ağır taş kapısının yedek anahtarı hâlâ kemerimde. Ama unutma; Sevra merdiven başını tutuyor. Onun eşiğinden geçmeden aşağıdaki tablet odalarına inemezsin."),
        ],
        "d5_s09_sevra_kapisi": [
            line(None, "Kül Manastırı, Başrahip'in adamları tarafından işgal edilmeden önce eski bir Kefe tapınağıydı; Sevra da tapınağın hayatta kalan son rahibelerinden biri olduğu için Arşiv bekçisi olarak burada gözetim altında tutuluyor. Dışarıdaki nöbetlere bile yalnızca Başrahip'in izniyle çıkabiliyor."),
            line(None, "Dar merdivenlerin başında açılan odası tek mumlu, taş duvarlı ve soğuk. Alçak masanın hemen yanındaki duvarda küçük bir kız çocuğunun kemik tespihi asılı. Sevra sırtı kapıya dönük oturmuş, parmaklarının arasında taşıdığı bir başka işareti sayıyor."),
            line("Rahibe Sevra", "Geldin demek, yolcu. Seni ne çağırdım ne de beklediğimi gizledim. Konuşmaya mı geldin, yoksa o masadaki şifreyi kılıçla almaya mı? Hangisine hazırsan adını koy."),
        ],
        "d5_s10_sevra_yuzlesme": [
            line(None, "Sevra kemik tespihini bileğine dolayıp önüne dönüyor. Tek mumun titrek alevi yüzündeki derin çizgileri bir harita gibi aydınlatıyor; bu gözler yedi yıldır gerçek bir uyku görmemiş."),
            line("Rahibe Sevra", "Taş'ın otuz altıncı yüzü boşuna çatlamadı. Çatlak bir yüz bir insandı; ve o insanı karanlığa sürükleyen el senin yüzünü taşıyordu. Bunu anladığım gün Arşiv kapısının mühür taşını kırdım ama kimseye tek söz edemedim."),
        ],
        "d5_s11_sevra_muttefik": [
            line(None, "Sevra yerinden kalkıp duvar çivisindeki çocuk tespihini nazikçe indiriyor; boncukları parmaklarında son kez sayarken sesi çatallanıyor ama dik duruşundan ödün vermiyor."),
            line("Rahibe Sevra", "Arşiv'in yer altı kapısı üç işaretle açılır: ilkini biliyorsun, otuz altı. İkincisi Kefe'nin ilk yemini. Üçüncüsü de kız kardeşimin adıdır. Şu tespih parçasını da al; yedi yıldır bende yalnızca ağırlıktı."),
            line("Rahibe Sevra", "Bir de bunu aklında tut: Başrahip'in yüzyıllardır silinen adı. Birinci Yolcu'ydu o; Taş'a ilk kendi adını veren. O ismi artık benden başka bilen kalmadı; kulede gerektiğinde yüzüne karşı haykır."),
        ],
        "d5_s11b_sevra_krizi": [
            line(None, "Sevra tek hamlede ayağa fırlıyor; ince kemik tespihi bileğinin etrafında bir kırbaç gibi gergin. Dışarıdan ağır sürgü gürültüsü geliyor; koridorun başındaki nöbetçi kapıyı mühürlemiş, avludan uyarı çanları çalmaya başlıyor."),
            line("Rahibe Sevra", "Sana güvendiğim her güne lanet olsun! Seni Başrahip'in önüne çıkarmadan bu merdivenden tek adım aşağı indirmeyeceğim, otuz altıncının kaçak gölgesi!"),
        ],
        "d5_s12_arsiv_inis": [
            line(None, "Taş sarmal merdiven yerin derinliklerine doğru ağır, boğucu bir karanlığın içine iniyor. Her basamakta hava soğuyor; parmaklarını duvarlara sürdüğünde taşlara çekiçle kazınmış sayılar eline geliyor: otuz altı, otuz altı, otuz altı."),
            line(None, "Merdivenin sonunda devasa, yuvarlak bir taş kapak yolu kesiyor. Ortadaki eski kilidin üç ayrı çentiği var; anahtarını, şifreni, maymuncuğunu ya da bilek gücünü burada konuşturmalısın."),
        ],
        "d5_s13_arsiv_koridoru": [
            line(None, "Kapak kayıp açıldığında yüzüne yüzyıllardır kapalı kalmış kuru toz ve eski kil kokusu çarpıyor. Uzun koridorun iki yanı tavana kadar uzanan taş raflarla örülü; her rafta sıra sıra dizilmiş yüzlerce kil tablet duruyor."),
            line(None, "Her tabletin üstünde bir rakam, bir isim ve bir yıl yazılı; toz tabakasının üstünde tek bir parmak izi yok. Koridor az ileride iki ayrı galeriye ayrılıyor: solda okuma masalarının bulunduğu Tablet Salonu, sağda ise gölgeli Heykel Odası."),
        ],
        "d5_s14_tablet_salonu": [
            line(None, "Geniş salonun tam ortasında tek parça siyah taştan oyulmuş uzun bir masa var. Yüzlerce kil tablet özenle yan yana serilmiş; bir yüzleri eski Hüküm rünleriyle, diğer yüzleri ise bildiğin Drakmor alfabesiyle kazınmış."),
            line(None, "Yazıların dili soğuk, rakamları ürkütücü; her satır bir deneyin kaydı gibi tutulmuş. Eldeki parşömenleri eşleyebilir, kendi gözlerinle rünleri çözebilir ya da yanındaki bir yoldaşın bilgisinden yararlanabilirsin."),
        ],
        "d5_s15_heykel_odasi": [
            line(None, "Dairesel odanın içinde insan boyunda otuz beş gri taş heykel yarım halka biçiminde sıralanmış; hepsi kollarını iki yanına indirmiş, taş gözlerini kapatmış duruyor. Ve dikkatle baktığında her birinin yüzünde aynı çizgiyi görüyorsun: soldan sağa inen derin bir çatlak."),
            line(None, "Otuz altıncı heykelin olması gereken yer tamamen boş; ortada yalnızca üstü rünlerle oyulmuş alçak bir taş kaide var. Kaidenin kenarında taze kazınmış tek cümle seçiliyor: 'Kardeşin geçti. İlk Mühür arka duvarda.'"),
        ],
        "d5_s16_ilk_muhur_odasi": [
            line(None, "Arka duvar gizli bir dişli sesiyle yana kayarak yuvarlak, penceresiz bir odaya açılıyor. Tam ortada diz boyu bir sunağın üstünde parlak siyah bir obsidyen levha yatıyor; tepesinde derin harflerle tek sözcük kazınmış: 'Kafes'."),
            line(None, "Kelimenin altında üç sütun halinde uzanan karmaşık bir denklem var. Bunu tam anlamıyla çözmek için parşömenle tablet bilgisini birleştirebilir, rün ustalığını kullanabilir, zarı deneyebilir ya da gerçeği bırakıp çıkabilirsin."),
        ],
        "d5_s17_vael_muhru": [
            line(None, "Obsidyen levhanın hemen solundaki duvar nişinde kadife beze sarılı pirinç bir mühür parlıyor: Lonca'nın Yüksek Kontrol Mührü. Tüccar Vael'in Kervan Kavşağı'nda senden bu kadar ısrarla istediği emanet tam da bu."),
            line(None, "Mührü cebine koymak Vael'le kurduğun ortaklığı Kule'nin kapısına kadar taşımak demek; iki taş arasında parçalamaksa Taş'ın bir tüccarın tezgâhına dönmesini sonsuza dek engellemek. Sessiz odada yalnızca kendi soluğun duyuluyor."),
        ],
        "d5_s18_miranin_mesaji": [
            line(None, "Mühür odasından çıkarken ağır taş kapının iç pervazında beyaz tebeşirle çizilmiş küçük bir yön oku görüyorsun. Okun hemen altında parmak iziyle sürülmüş taze, koyu bir kan lekesi kuruyor."),
            line(None, "Lekelerin yanında titrek ama aceleci bir kömür el yazısı seçiliyor: 'Yukarı çık. Siyah Kule'nin köprüsünde seni bekliyorum. Bu yedinci ve son şansımız, kardeşim.' Mira senden yalnızca saatler önce buradaymış."),
        ],
        "d5_s19_alarm": [
            line(None, "Yukarı merdivenlerden avluya fırladığın an manastırın üç kulesindeki büyük tunç çanlar aynı anda çalmaya başlıyor; her vuruş taş duvarlarda ölmüş bir yolcunun adıyla yankılanıyor. Avlu meşaleli yüzlerce mürit tarafından çevrelenmiş."),
            line(None, "Halkanın tam ortasında gözleri kireç gibi beyaz, beli bükük ama başı dik yaşlı bir adam dikiliyor: Başrahip. Görmeyen gözleri doğrudan göğsündeki zarı bulmuş gibi tam sana çevriliyor."),
            line("Başrahip", "Otuz altıncı, oyun bitti. Tam yedi kez kaçtın, yedinci de zincire geri dönecek!"),
        ],
        "d5_s20_kul_icinde_kacis": [
            line(None, "Müritler meşaleleri üst geçitlere ve saman balyalarına fırlatıyor; siyah taş koridorlar bir anda boğucu bir duman ve kül fırtınasıyla doluyor. Arka kapıya çıkan yan dehlize doğru her köşe başı kılıçlı nöbetçilerle tutulmuş."),
            line(None, "Gözlerin dumanın içinde yanarken çanların gümbürtüsü kulaklarını sağır ediyor. Önündeki sarmal kalabalığı kılıçla yarabilir, dumanın karanlığından gölge gibi süzülebilir ya da öğrendiğin savaş duruşuyla yarabilirsin."),
        ],
        "d5_s21_catilar": [
            line(None, "Koridorlar alevlerle kapanınca dar bir servis merdiveninden Manastırın dik kiremitli damlarına çıkıyorsun. Ayaklarının altındaki eğik taşlar yılların külü ve yağmur yosunuyla buz gibi kaygan; aşağıdaki avluda meşaleler kaynaşıyor."),
            line(None, "Arka kuleye giden tek yol, iki dam arasında açılan üç adım genişliğindeki karanlık boşluk. Arkandan yükselen bağırtılar yaklaşırken hangi tekniğe güveneceğine havada karar vereceksin."),
        ],
        "d5_s22_sevranin_kapisi": [
            line(None, "Damdan kıvrılarak inen dar taş merdivenin dibinde dış yamaca açılan ağır, demir kaplamalı arka kapı duruyor. Yukarıda Başrahip'in boğuk emirleri, merdivenlerde ise koşarak yaklaşan zırhlı müritlerin çelik sesleri birbirine karışıyor."),
            line(None, "Kapının yanındaki derin duvara yaslanmış tek bir gölge fark ediyorsun; bekleyen biri de olabilir, rüzgârda sallanan pelerinli bir heykel de. Demir kolu çekmek ya da o gölgeye doğru adım atmak için yalnızca birkaç nefesin var."),
        ],
        "d5_s23_manastir_disi": [
            line(None, "Ağır kapı arkandan kapandığı an dağın dondurucu gece rüzgârı yanan ciğerlerine doluyor. Manastır kayalığından aşağı kıvrılan keçi yolu gevşek çakıllarla dolu; doğu ufkunda günün ilk soluk mor ışığı beliriyor."),
            line(None, "Geride kalan tepede çan sesleri dumanın içinde giderek boğuluyor. İstersen kayalık kovuğunda soluklanıp yaralarını sar, istersen kaçışta kaptığın erzakla karnını doyur, istersen hiç durmadan in."),
        ],
        "d5_s24_yamac": [
            line(None, "Dik yamacın eteğine vardığında dar bir nehir yatağı önüne çıkıyor; kara sular kayalara çarpıp akıyor. Nehrin üstünde yarısı çökmüş, dev kalaslar ve kalın demir zincirlerle ayakta tutulan Kırık Köprü uzanıyor."),
            line(None, "Köprünün öbür yakasında ise karanlığın kalbinden göğe yükselen o devasa siluet yükseliyor: Siyah Kule. Taş gövdesindeki her dar pencere, uyanık bir göz gibi doğrudan seni izliyor."),
        ],
        "d5_s25_gun5_sonu": [
            line(None, "Kırık Köprü'nün yakasındaki taş kemerin altında görünmeyecek kadar küçük bir ateş yakıyorsun. Başının üstünde yükselen Siyah Kule bütün gece boyunca ay ışığını ikiye bölüyor; rüzgâr suyun üstünden buz gibi esiyor."),
            line(None, "Avucundaki Kader Zarı artık rastgele titremiyor; ateşin ışığında her yüzeyinde kısa, yakıcı bir çizgi parlıyor, sanki geleceğin haritasını kemik üstüne kazıyor."),
            line("Kendi Sesin", "Beşinci gün geride kaldı. Taş'ın ve Mira'nın sırrını çözdün. Ama yarın köprüyü geçmek, bugüne dek verdiğin bütün savaşlardan ağır olacak."),
        ],
    }
    patch_scene_dialogue(s, expansions)

    # Ek seçimler: Sevra kapısı (tespih catch-up + gözlem + yoldaş), Alarm, Çatılar, Revir/Arşiv şifa, Vesk/Arşiv İrfan & Kılıç/Gölge
    append_choices(
        s["d5_s01_kul_yamaci"],
        [
            make_choice(
                "c01_yoldas_yamac",
                "Yoldaşınla yamacın rüzgârına karşı manastır surlarını değerlendir.",
                next_scene_id="d5_s01_kul_yamaci",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "yamac_yoldas_konusuldu"],
                set_flags=["yamac_yoldas_konusuldu"],
                response_dialogue=[
                    line(None, "Yukarıdaki duman sütununa bakarken yoldaşın omuz başında durup rüzgâr yönünü gösteriyor; duvarların en zayıf olduğu saat gün doğumuna denk geliyor."),
                    line(None, "Kısa ama sağlam bir güven duygusuyla sırt çantanı yerleştiriyorsun."),
                ],
            ),
        ],
    )

    append_choices(
        s["d5_s03_baca_girisi"],
        [
            make_choice(
                "c03_keskin_goz",
                "Kurum akışını okuyup bacadaki taş çıkıntılardan sessizce süzül.",
                next_scene_id="d5_s06_manastir_avlusu",
                required_skills=["golge_keskin_goz"],
                set_flags=["baca_gizli_gecis", "baca_keskin_goz"],
                response_dialogue=[
                    line(None, "Sıcak hava akımının çektiği kenarı gözlerinle hemen seçiyorsun; ellerin bile yanmadan taş çıkıntılardan yukarı tırmanıyorsun."),
                    line(None, "Havalandırma menfezini yana ittiğinde müritlerin arkasından Manastır Avlusu'na ayak basıyorsun."),
                ],
            )
        ],
        before_last=False,
    )

    append_choices(
        s["d5_s09_sevra_kapisi"],
        [
            make_choice(
                "c09_sunak_tespih",
                "Eşikteki eski Kefe sunağının gevşek taşını yokla.",
                next_scene_id="d5_s09_sevra_kapisi",
                stay_in_scene=True,
                forbidden_flags=["tespih_parcasi_alindi"],
                set_flags=["tespih_parcasi_alindi", "sevra_sunak_tespihi"],
                response_dialogue=[
                    line(None, "Kefe yazıtının altındaki boşlukta ince, soluk bir kemik tespih tanesi buluyorsun; Sevra'nın duvardaki eksik parçasının eşi bu."),
                    line(None, "Tespihi avucuna sakladığında odanın içindeki mum alevi aniden titriyor."),
                ],
            ),
            make_choice(
                "c09_oda_suz",
                "Sevra arkasını dönmüşken duvardaki tespihi ve kağıtları incele.",
                next_scene_id="d5_s09_sevra_kapisi",
                stay_in_scene=True,
                forbidden_flags=["sevra_oda_incelendi"],
                set_flags=["sevra_oda_incelendi"],
                response_dialogue=[
                    line(None, "Duvar taşında yedi ayrı çentik ve çocuk eli büyüklüğünde kararmış bir mühür izi duruyor; Sevra burayı anı mezarlığına çevirmiş."),
                    line("Rahibe Sevra", "Gördüklerin bittiyse masaya gel. Vaktimiz ikimiz için de azalıyor."),
                ],
            ),
            make_choice(
                "c09_yoldas_kapi",
                "Yoldaşının işaretiyle eşikteki olası bir tuzağı gözden geçir.",
                next_scene_id="d5_s09_sevra_kapisi",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "sevra_kapi_yoldas"],
                set_flags=["sevra_kapi_yoldas"],
                response_dialogue=[
                    line(None, "Yanında yürüyen kişi merdiven kenarındaki alarm zilinin telini sessizce gösterir; farkında olmadan basmaktan kurtuluyorsun."),
                    line(None, "Odanın içine çok daha temkinli bir adımla giriyorsun."),
                ],
            ),
        ],
    )

    append_choices(
        s["d5_s11_sevra_muttefik"],
        [
            make_choice(
                "c11_sevra_merhem",
                "Sevra'nın Arşiv yolculuğu için verdiği temiz sargı bezini ve şifalı otları al.",
                next_scene_id="d5_s11_sevra_muttefik",
                stay_in_scene=True,
                forbidden_flags=["sevra_merhem_verdi"],
                stat_changes={"health": 8, "thirst": 6},
                set_flags=["sevra_merhem_verdi"],
                response_dialogue=[
                    line("Rahibe Sevra", "Yaraların derin yolcu. Aşağıdaki rutubette çürümesinler diye şu bezi ve kaynamış suyu saklamıştım."),
                    line(None, "Sıcak su ve temiz sargı, manastır içindeki yorgunluğunu bir anda hafifletiyor."),
                ],
            )
        ],
    )

    append_choices(
        s["d5_s13_arsiv_koridoru"],
        [
            make_choice(
                "c14_sarnic_su",
                "Arşiv kenarındaki süzgeçli taş oluktan temiz su iç ve soluklan.",
                next_scene_id="d5_s13_arsiv_koridoru",
                stay_in_scene=True,
                forbidden_flags=["arsiv_suyu_icildi"],
                stat_changes={"thirst": 10, "health": 6},
                set_flags=["arsiv_suyu_icildi"],
                response_dialogue=[
                    line(None, "Tapınak döneminden kalma kireç taşından süzülen su buz gibi ve temiz; çatlamış dudakların yeniden canlanıyor."),
                    line(None, "Soğuk taşlara yaslanıp birkaç derin nefes aldıktan sonra kendini daha dinç hissediyorsun."),
                ],
            ),
            make_choice(
                "c14_yoldas_arsiv",
                "Yoldaşına duvar raflarındaki tarih sırasını incelet.",
                next_scene_id="d5_s13_arsiv_koridoru",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "arsiv_yoldas_bakti"],
                set_flags=["arsiv_yoldas_bakti"],
                response_dialogue=[
                    line(None, "Birlikte en eski tablet sırasına göz gezdiriyorsunuz: bütün tarihler otuz altışar yıllık aralıklarla kesiliyor."),
                    line(None, "Her döngü neredeyse aynı yerde, aynı taş kulede noktalanmış."),
                ],
            ),
        ],
    )

    # d5_s14_tablet_salonu: c15_arsivi_yak hafif negatif sağlık ki Sohbetçi rasgele yakmasın!
    for c in s["d5_s14_tablet_salonu"]["choices"]:
        if c["id"] == "c15_arsivi_yak":
            c["stat_changes"] = {"health": -4}

    # d5_s16_ilk_muhur_odasi: İrfan Rün Okuyucu & Marn+Rün alternatifleri -> parşömensiz Sohbetçi/Hedefçi de Asıl Hikaye açabilsin
    append_choices(
        s["d5_s16_ilk_muhur_odasi"],
        [
            make_choice(
                "c17_run_ile_coz",
                "İrfan rün bilginle obsidyen levhadaki üç sütunu parşömensiz çöz.",
                next_scene_id="d5_s17_vael_muhru",
                required_flags=["arsiv_runlari_okundu"],
                required_skills=["irfan_run_okuyucu"],
                forbidden_flags=["arsiv_yakildi"],
                stat_changes={"fate_tokens": 1},
                set_flags=["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"],
                response_dialogue=[
                    line(None, "Salonda çözdüğün rünleri hafızandaki İrfan bilginle birleştirip levhanın üç sütununu tek nefeste okuyorsun."),
                    line(None, "Obsidyen yüzeyi mavi bir çizgiyle parlayıp söndüğünde Kafes'in gerçek kilidini ilk kez zihninde açmış oluyorsun."),
                ],
            ),
            make_choice(
                "c17_marn_run_coz",
                "Marn'ın tablet notlarıyla rünleri yan yana koyup levhayı çöz.",
                next_scene_id="d5_s17_vael_muhru",
                required_flags=["marn_tabletleri_okudu", "arsiv_runlari_okundu"],
                forbidden_flags=["arsiv_yakildi"],
                stat_changes={"fate_tokens": 1},
                set_flags=["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"],
                response_dialogue=[
                    line("Marn", "Bu iki sütun tabletteki sayılarla tam oturuyor! Kafes sadece taş değil, iradeyi bölen bir mekanizma!"),
                    line(None, "Marn'ın sesi karanlık odada yankılanırken levhanın üstündeki mühür soluk bir ışıkla açılıyor."),
                ],
            ),
        ],
        before_last=False,
    )

    append_choices(
        s["d5_s18_miranin_mesaji"],
        [
            make_choice(
                "c19_maske_nisi",
                "Yazının üstündeki çatlak duvar taşını yokla; arkadaki gizli oyuğa bak.",
                next_scene_id="d5_s18_miranin_mesaji",
                stay_in_scene=True,
                forbidden_flags=["kule_maskesi_bulundu"],
                stat_changes={"health": -3},
                set_flags=["kule_maskesi_bulundu", "maske_arsivden_alindi"],
                response_dialogue=[
                    line(None, "Keskin taş kenarı avucunu hafifçe çizse de nişin içinden beze sarılı yarım bir Taş Maske çıkarıyorsun; Mira bunu senin için bırakmış."),
                    line(None, "Maskeyi çantana koyduğunda avucundaki zar tek bir kez güçlüce parlıyor."),
                ],
            ),
            make_choice(
                "c19_yoldas_not",
                "Mira'nın kömürle çizdiği yazıyı yoldaşınla birlikte değerlendir.",
                next_scene_id="d5_s18_miranin_mesaji",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "mira_notu_yoldasla"],
                set_flags=["mira_notu_yoldasla"],
                response_dialogue=[
                    line(None, "Yoldaşın elindeki işareti süzüp başını sallar: 'Kardeşin hâlâ yaşıyor ve senin geldiğini biliyor.'"),
                    line(None, "İz sürmekten yorulmuş göğsün yeniden güç buluyor."),
                ],
            ),
        ],
    )

    append_choices(
        s["d5_s19_alarm"],
        [
            make_choice(
                "c20_can_say",
                "Çanların yankı aralığından nöbetçilerin yer değiştirdiği anı hesapla.",
                next_scene_id="d5_s19_alarm",
                stay_in_scene=True,
                forbidden_flags=["alarm_can_hesaplandi"],
                set_flags=["alarm_can_hesaplandi"],
                response_dialogue=[
                    line(None, "Her üçüncü çan vuruşunda meşalelerin batı kemerinden doğuya kaydığını görüyorsun; kaçış için kısa bir boşluk açılacak."),
                    line(None, "Başrahip'in kör bakışları arasından sağ kanattaki taş merdiveni gözüne kestiriyorsun."),
                ],
            ),
            make_choice(
                "c20_kilic_cikis",
                "Kalkan duruşuyla önündeki iki müridi savuşturup geçide dal.",
                next_scene_id="d5_s20_kul_icinde_kacis",
                required_skills=["kilic_sert_kabuk"],
                set_flags=["kilicla_alarm_yarildi"],
                response_dialogue=[
                    line(None, "Sert Kabuk duruşunla omzunu ilk mızrağa verip iki müridi duvar dibine savuruyorsun."),
                    line(None, "Çember yarıldığı an dumanlı üst koridora dalıp arkanda yalnızca şaşkın çığlıklar bırakıyorsun."),
                ],
            ),
            make_choice(
                "c20_golge_cikis",
                "Dumanın yönünü izleyip nöbetçilerin kör noktasından dehlize süzül.",
                next_scene_id="d5_s20_kul_icinde_kacis",
                required_skills=["golge_keskin_goz"],
                set_flags=["golgeyle_alarm_asildi"],
                response_dialogue=[
                    line(None, "Meşale alevlerinin kör bıraktığı kemer gölgesini milimine kadar hesaplayıp sessizce kenardan akıyorsun."),
                    line(None, "Başrahip dönene kadar çoktan yan koridorun karanlığına varmış oluyorsun."),
                ],
            ),
        ],
    )

    append_choices(
        s["d5_s20_kul_icinde_kacis"],
        [
            make_choice(
                "c21_sert_kabuk_yar",
                "Sert Kabuk refleksinle yanan kirişin altından zırhını siper edip geç.",
                next_scene_id="d5_s21_catilar",
                required_skills=["kilic_sert_kabuk"],
                set_flags=["duman_kalkanla_asildi"],
                response_dialogue=[
                    line(None, "Çöken kirişten sıçrayan közleri zırhının omuzluğuyla savuşturup dumanlı barikatı zar atmadan yarıp geçiyorsun."),
                    line(None, "Alevlerin içinden fırlayıp kiremitli çatı merdivenine ulaşıyorsun."),
                ],
            )
        ],
    )

    append_choices(
        s["d5_s21_catilar"],
        [
            make_choice(
                "c22_soluklan",
                "Kiremitlerin eğiminde diz çöküp rüzgârın yönünü tart.",
                next_scene_id="d5_s21_catilar",
                stay_in_scene=True,
                forbidden_flags=["cati_ruzgari_olculdu"],
                set_flags=["cati_ruzgari_olculdu"],
                response_dialogue=[
                    line(None, "Kül tabakasının kalınlığını ayağının ucuyla yoklayıp basacak sağlam kiriş hizasını belirliyorsun."),
                    line(None, "Karşı çatıdaki demir baca ayağı sıçrayışta tutunabileceğin kadar yakın duruyor."),
                ],
            ),
            make_choice(
                "c22_golge_atla",
                "Duman perdesini siper alıp kiremitlerin kenarından sessizce sek.",
                next_scene_id=None,
                requires_dice=True,
                dice_tag="stealth",
                dice_outcomes=five_band(
                    outcome("Ayağın kaygan külde boşluğa düşüyor; omzun karşı saçaktaki taş çıkıntıya sertçe çarpıyor.", "d5_s22_sevranin_kapisi", stats={"health": -12}, set_flags=["catidan_dustu"]),
                    outcome("Kiremitlerden biri kırılıp avluya yuvarlanıyor; bacağını hafifçe burkarak karşı dama düşüyorsun.", "d5_s22_sevranin_kapisi", stats={"health": -5}),
                    outcome("Çatı aralığını tam kenardan atlayıp kiremitlerin arasına sessizce çömeliyorsun.", "d5_s22_sevranin_kapisi"),
                    outcome("Tek bir taş bile oynatmadan dumanın içinden akıp arka kule saçaklarına tutunuyorsun.", "d5_s22_sevranin_kapisi", set_flags=["catilardan_sessiz_gecti"]),
                    outcome("Kuş gibi hafif bir sıçrayışla arka kule merdivenine iniyorsun; müritler hâlâ öteki çatıda seni arıyor.", "d5_s22_sevranin_kapisi", stats={"fate_tokens": 1}, set_flags=["catilardan_kusursuz_gecti"]),
                ),
            ),
        ],
    )

    resp5 = {
        ("d5_s01_kul_yamaci", "c01_sirt_cantasi"): [
            line("Dağar", "Akıllı seçim. Kule yolunda elin dolu olmazsa ölmezsin; çantayı iyi sırtla."),
            line(None, "Ekstra bölmeli sırt çantasını bağlayıp soğuk patikanın dik taşlarına doğru tırmanıyorsun."),
        ],
        ("d5_s01_kul_yamaci", "c01_demir_kilic"): [
            line("Dağar", "Demir kılıç kemik zırha çarpınca kıvılcım çıkarır. İyi kullan."),
            line(None, "Ağır kılıcı kemerine asıp yamacın gri kayalıklarına tırmanmaya başlıyorsun."),
        ],
        ("d5_s01_kul_yamaci", "c01_yukari"): [
            line(None, "Dağar'a baş selamı verip hiçbir şey almadan sarp yamaca vuruyorsun; keskin ayaz boğazını kurutuyor."),
            line(None, "Yarım saatlik zorlu bir tırmanışın ardından Manastır'ın siyah surlarını tepeden gören bir sırta ulaşıyorsun."),
        ],
        ("d5_s02_manastir_gozlem", "c02_baca"): [
            line(None, "Kayaların kovuklarından sürünerek ocak bacalarının tüten ağzına yaklaşıyorsun; sıcak kül yüzüne vuruyor."),
            line(None, "Dar deliğin kenarında aşağı inen isli taş basamaklar seçiliyor."),
        ],
        ("d5_s02_manastir_gozlem", "c02_hacilar"): [
            line(None, "Başlığını yüzüne çekip yamacın eteğindeki sessiz hacı kafilesinin kuyruğuna karışıyorsun."),
            line(None, "Her adımında taş kemerli büyük kapı ve zırhlı iki nöbetçi biraz daha büyüyor."),
        ],
        ("d5_s02_manastir_gozlem", "c02_sarnic"): [
            line(None, "Duvarların altındaki yosunlu kaya yarığından eski su sarnıcının paslı ızgarasına iniyorsun."),
            line(None, "İçeriden karanlık ve soğuk rutubet kokusu yükseliyor."),
        ],
        ("d5_s03_baca_girisi", "c03_pelerin"): [
            line(None, "Kül Pelerini'ni omuzlarına çektiğin an bacanın kurum rengiyle tamamen bütünleşiyorsun; nöbetçiler yukarı bile bakmıyor."),
            line(None, "Menfez kapağını aralayıp manastır avlusunun kuytu köşesine iniyorsun."),
        ],
        ("d5_s04_hacilar_kapisi", "c04_tespih"): [
            line(None, "Kemik tespih tanesini parmaklarının arasında tuttuğunda nöbetçi başını eğip tek kelime etmeden kenara çekiliyor."),
            line(None, "Taş kemerin altından geçip kalabalık avluya adım atıyorsun."),
        ],
        ("d5_s04_hacilar_kapisi", "c04_lonca"): [
            line(None, "Lonca'nın gümüş mührünü gösterince nöbetçi Vael'in adını mırıldanıp kapıyı hızla açıyor."),
            line(None, "Demir parmaklıkların ötesine geçip avlunun kenarına süzülüyorsun."),
        ],
        ("d5_s05_sarnic_girisi", "c05_muhur"): [
            line(None, "Tüneldeki Kefe mührü paslı yuvaya tam oturuyor; taş mekanizma yumuşak bir uğultuyla açılıyor."),
            line(None, "Serin su kemerinin içinden geçerek manastır avlusundaki kuru çeşmenin dibine çıkıyorsun."),
        ],
        ("d5_s05_sarnic_girisi", "c05_maymuncuk"): [
            line(None, "Maymuncuk Yadigârı ince pas tabakasını kırıp kilit dilini düşürüyor; ızgarayı sessizce yana çekiyorsun."),
            line(None, "Sarnıç tünellerini izleyip kimseye görünmeden avluya çıkıyorsun."),
        ],
        ("d5_s06_manastir_avlusu", "c06_revir"): [
            line(None, "Tamsin'in işaret ettiği kemerli yan kapıdan girip uzun revir koğuşunun eşiğine ulaşıyorsun."),
            line(None, "İçeriden kurumuş otların buğusu ve alçak inlemeler geliyor."),
        ],
        ("d5_s06_manastir_avlusu", "c06_sevra"): [
            line(None, "Mürit sıralarının arkasından süzülüp Arşiv kulesine bağlanan dar yan koridora yöneliyorsun."),
            line(None, "Gölgelerin arasında eski bir terazi zinciri belli belirsiz ışıldıyor."),
        ],
        ("d5_s07_revir", "c07_cik"): [
            line("Yelda", "Dikkatli yürü, yolcu. Bu taş duvarların kulakları gece bile açıktır."),
            line(None, "Revirden çıkıp yeniden rüzgârın estiği geniş manastır avlusuna adım atıyorsun."),
        ],
        ("d5_s08_vesk_bulusmasi", "c08_anahtar"): [
            line("Vesk", "Bunu benden aldığını kimseye söyleme. Şimdi yukarı çık; Sevra seni bekliyor."),
            line(None, "Soğuk demir anahtarı cebine koyup Arşiv kulesinin merdivenine çıkıyorsun."),
        ],
        ("d5_s08_vesk_bulusmasi", "c08_vesk_savas"): [
            line(None, "Kılıcını çektiğin an Vesk de savunmaya geçiyor; dar koridorda kısa, acımasız bir çarpışma yaşanıyor."),
            line(None, "Yaran sızlasa da Vesk karanlığın içine çekilirken sen Sevra'nın kapısına doğru ilerliyorsun."),
        ],
        ("d5_s08_vesk_bulusmasi", "c08_vesk_gec"): [
            line(None, "Vesk'in yorgun yüzüne hiçbir karşılık vermeden yanından geçip taş basamaklara yöneliyorsun."),
            line(None, "Arkandan yalnızca bir fenerin tıklama sesi duyuluyor."),
        ],
        ("d5_s09_sevra_kapisi", "c09_gir"): [
            line(None, "Eşiği aşıp küçük ahşap tabureye oturuyorsun; mum ışığı ikinizin de yüzündeki izleri birbirine düşürüyor."),
            line("Rahibe Sevra", "Şimdi anlat bakalım, yolcu. Bu son gelişin mi, yoksa yine kaçıyor musun?"),
        ],
        ("d5_s10_sevra_yuzlesme", "c10_kardes"): [
            line(None, "Kız kardeşinin adını ve elindeki kemik tespihini söylediğinde Sevra'nın nefesinin kesildiğini duyuyorsun."),
            line("Rahibe Sevra", "Onun adını nereden... Demek bütün bu yıllar boşuna beklemedim. Otur, sana gerçek yolu vereceğim."),
        ],
        ("d5_s10_sevra_yuzlesme", "c10_tehdit"): [
            line(None, "Kılıcının ucunu kaldırdığın an Sevra geri sıçrıyor; bileğindeki kesik tespih koluna çarpıp yakıcı bir iz bırakıyor."),
            line("Rahibe Sevra", "Öyle olsun! Başrahip'in kölelerinden hiç farkın yokmuş!"),
        ],
        ("d5_s10_sevra_yuzlesme", "c10_dinle"): [
            line("Rahibe Sevra", "Susman hiçbir şeyi değiştirmez; seni Taş'ın önüne çıkarmazsam bu duvarlar üstüme yıkılır!"),
            line(None, "Dışarıdan kilit çevrilme sesi gelirken Sevra kapıya doğru atılıyor."),
        ],
        ("d5_s11_sevra_muttefik", "c11_sifre"): [
            line("Rahibe Sevra", "İlk kelime: Otuz Altı. İkinci kelime: Kefe. Üçüncüsü: kız kardeşimin adı. Bir de Başrahip'in o silinen adı... Unutma, onun adı artık elindeki en keskin silah."),
            line(None, "Arşiv merdiveninin ağır kilidine giden taş basamaklara iniyorsun."),
        ],
        ("d5_s12_arsiv_inis", "c13_sifreyle"): [
            line(None, "Üç kadim kelimeyi taş diskin üstündeki rün halkalarına çevirdiğinde kilit ağır bir gıcırtıyla çözülüyor."),
            line(None, "Arşiv koridorunun serin karanlığı önüne açılıyor."),
        ],
        ("d5_s12_arsiv_inis", "c13_anahtarla"): [
            line(None, "Vesk'in bıraktığı demir anahtarı deliğe oturtup iki kez çeviriyorsun; taş kapak yana kayıyor."),
            line(None, "Aşağıdaki yüzlerce yıllık kil tablet odasına adım atıyorsun."),
        ],
        ("d5_s12_arsiv_inis", "c13_maymuncuk"): [
            line(None, "Maymuncuk Yadigârı'nın ucunu taşın içindeki pime yaslayıp sabırla çeviriyorsun; taş sürgü bir anda boşalıyor."),
            line(None, "Serin toz kokusuyla dolu Arşiv koridoruna süzülüyorsun."),
        ],
        ("d5_s13_arsiv_koridoru", "c14_tablet"): [
            line(None, "Sol taraftaki kemerden geçip uzun kil tablet masasının kurulduğu geniş okuma salonuna giriyorsun."),
            line(None, "Hafif küf kokusu altında yüzlerce eski kayıt gözlerinin önüne seriliyor."),
        ],
        ("d5_s13_arsiv_koridoru", "c14_heykel"): [
            line(None, "Tablet raflarını geçip sağ taraftaki loş, daire biçimli Heykel Odası'na yöneliyorsun."),
            line(None, "Otuz beş taş figür sessiz bir yarım halka içinde seni karşılıyor."),
        ],
        ("d5_s14_tablet_salonu", "c15_devam"): [
            line(None, "Masa başındaki okumalardan gözlerini kaldırıp yan galeriden Heykel Odası'na geçiyorsun."),
            line(None, "Taş gölgeler loş ışıkta dev heykellere dönüşüyor."),
        ],
        ("d5_s15_heykel_odasi", "c16_duvar"): [
            line(None, "Otuz beş heykelin soğuk bakışları arasından geçip kaidenin ardındaki taş duvarı yokluyorsun."),
            line(None, "Elinin bastırdığı gevşek bir rün taşı içeri göçünce İlk Mühür Odası açılıyor."),
        ],
        ("d5_s16_ilk_muhur_odasi", "c17_tam_coz"): [
            line(None, "Şapel Parşömeni ile Arşiv rünlerini obsidyen levhanın üç sütunuyla birleştirdiğinde bütün düğüm çözülüyor: Taş bir kader dağıtıcısı değil, insanların korkusunu toplayan bir Kafes."),
            line(None, "Bilginin soğuk berraklığıyla Vael'in mühür nişine dönüyorsun."),
        ],
        ("d5_s16_ilk_muhur_odasi", "c17_marn_coz"): [
            line("Marn", "Şu sütuna bak! Parşömendeki hesap bu tabletlerle birebir tutuyor; Taş kırıldığında döngü değil, Kafes kırılacak!"),
            line(None, "İkiniz yan duvardaki küçük nişin önüne doğru ilerliyorsunuz."),
        ],
        ("d5_s16_ilk_muhur_odasi", "c17_birak"): [
            line(None, "Obsidyen levhanın soğuk kelimelerine daha fazla bakmadan küçük çıkış nişine doğru yürüyorsun."),
            line(None, "Karanlık odanın köşesinde parlayan pirinç bir mühür dikkatini çekiyor."),
        ],
        ("d5_s17_vael_muhru", "c18_vaele_sakla"): [
            line(None, "Lonca Kontrol Mührü'nü soğuk cebine kaydırıyorsun; metal ağırlığı Vael'in verdiği sözleri hatırlatıyor."),
            line(None, "Koridora çıktığında kapının iç pervazında taze tebeşir izleri seçiliyor."),
        ],
        ("d5_s17_vael_muhru", "c18_kir"): [
            line(None, "Pirinç mührü iki taş arasına koyup var gücünle indiriyorsun; keskin bir çatırtıyla mühür parçalanıp dağılıyor."),
            line(None, "Vael asla bu Taş'ın tüccarı olamayacak; şimdi çıkış kapısına dönüyorsun."),
        ],
        ("d5_s17_vael_muhru", "c18_gec"): [
            line(None, "Pirinç mühre elini bile sürmeden nişin önünden ayrılıp çıkış kapısına yöneliyorsun."),
            line(None, "Eşiğin yanındaki taş çerçevede yeni bırakılmış beyaz izler dikkatini çekiyor."),
        ],
        ("d5_s18_miranin_mesaji", "c19_cik"): [
            line(None, "Mira'nın yazısını zihnine mühürleyip taş merdivenlerden yukarı, avluya doğru koşmaya başlıyorsun."),
            line(None, "Basamaklar bittiği an manastırın büyük tunç çanları bir anda gürleyerek çalmaya başlıyor."),
        ],
        ("d5_s19_alarm", "c20_kos"): [
            line(None, "Başrahip'in emri havayı yararken en yakındaki yan geçide fırlayıp meşale halkasından kurtulmaya çalışıyorsun."),
            line(None, "Arka arkaya fırlatılan meşaleler koridoru anında yoğun bir duman bulutuna boğuyor."),
        ],
        ("d5_s22_sevranin_kapisi", "c23_kendin"): [
            line(None, "Paslı demir sürgüye bütün ağırlığınla yükleniyorsun; omzun taşa çarpıp acıyla burkulurken kilit sonunda kırılıyor."),
            line(None, "Soğuk gece havasına açılan kapıdan çıkıp sürgüyü ardında bırakıyorsun."),
        ],
        ("d5_s23_manastir_disi", "c24_dinlen"): [
            line(None, "Kayalığın rüzgârsız oyuğunda birkaç dakika dizlerini toplayıp kesik soluklarını düzene sokuyorsun."),
            line(None, "Ağrıyan kasların biraz olsun gevşedikten sonra yamacın eteklerine doğru yürüyorsun."),
        ],
        ("d5_s23_manastir_disi", "c24_yuru"): [
            line(None, "Hiç oyalanmadan gevşek taşların arasından yamaç aşağı hızla inmeye devam ediyorsun."),
            line(None, "Şafak morarırken önündeki nehir vadisi yavaş yavaş aydınlanıyor."),
        ],
        ("d5_s24_yamac", "c25_ilerle"): [
            line(None, "Köprünün ayakları altındaki taş kemerin gölgesine inip gece boyunca gizlenebileceğin dar bir sığınak seçiyorsun."),
            line(None, "Nehrin uğultusu kulaklarında dinlenirken beşinci günün son kamp ateşini yakıyorsun."),
        ],
        ("d5_s25_gun5_sonu", "c26_dinlen"): [
            line(None, "Sırtını köprü taşına dayayıp gözlerini yumuyorsun; kısa uykunda bile avucundaki zar sıcak bir nabız gibi atmayı sürdürüyor."),
            line(None, "Sabah sisi suya çöktüğünde Siyah Kule'nin önündeki üç orduyla birlikte uyanıyorsun."),
        ],
        ("d5_s25_gun5_sonu", "c26_not"): [
            line(None, "Közün ışığında cebinden çıkardığın yıpranmış sayfaya isimleri, mühürleri ve kafes sırrını tek tek yazıyorsun."),
            line(None, "Son satır bittiğinde ufukta altıncı günün gri sabahı ve köprünün sancakları beliriyor."),
        ],
    }
    add_responses(s, resp5)


# ==============================================================================
# 6. GÜN ZENGİNLEŞTİRMELERİ (Edebi prose + Zar yoğunluğu 5-7 hedefi + Seçenekler)
# ==============================================================================
def polish_day6(data):
    s = {sc["id"]: sc for sc in data["scenes"]}

    expansions = {
        "d6_s01_kirik_kopru_sabahi": [
            line(None, "Altıncı günün kurşuni şafağı kırık köprünün çökmüş kemerlerinden soğuk bir sis halinde yükseliyor. Siyah Kule'ye uzanan tek geçit bu yarısı nehire dökülmüş taş yol; kalan açıklık kalın demir zincirler ve çürümüş kalaslarla tutturulmuş."),
            line(None, "Köprünün iki yakasında üç ayrı güç birbirinin gözünün içine bakıyor. Kule kapısında Başrahip'in kemik beyazı kılıçlı müritleri bekliyor; sağ kıyıda Vael'in demir miğferli paralı askerleri düzenli saflar kurmuş. Sol yakadaki çamurun içinde ise köylerden ve kavşaktan toplanmış, eline ne geçtiyse silaha çevirmiş kalabalık bir halk ordusu nefesini tutmuş."),
            line("Kendi Sesin", "Üç taraf, çürümüş bir köprü ve arkasında Siyah Kule. Karşı kıyıdaki kampa geçmek bile ayrı bir sınav; seçeceğin taraf Mira'ya nasıl ulaşacağını belirleyecek."),
        ],
        "d6_s02_savas_kampi": [
            line(None, "Halk kampı kurutulmuş çamurdan siperler, yırtık çadır bezleri ve derme çatma ok kalkanlarından kurulmuş. Kadınlar son kalan kara ekmekleri eşit dilimlere bölüyor, yaşlı ustalar taşlarda tarım tırpanlarını biliyor. Kalabalığın arasından daha önce yardım ettiğin yüzler sana baş selamı veriyor."),
            line("İlke", "Adım İlke; bu yorgun insanların sözcülüğünü üstlendim. Siyah Kule'nin içinde kaybolan çocuklarımız, kardeşlerimiz var. Bugün köprüden geçeceğiz, ya bir yol bulacağız ya da bu nehrin sularına düşeceğiz. Senin yerin neresi, yolcu?"),
        ],
        "d6_s03_ikmal_cadiri": [
            line(None, "Kampın rüzgâr alan köşesinde Dağar'ın küçük katır arabası duruyor; yamacın ardından buraya nasıl inebildiğini artık kimse sormuyor. Çuvalların ağzı açık, yanında parlatılmış bakır mataralar ve acil şifa şişeleri dizili."),
            line("Dağar", "Son satış, arkadaş. Kule kapısından içeri giren bir daha altın harcamaz; elinde ne varsa şimdi yaşamana bakacak şeye çevir."),
        ],
        "d6_s04_halk_meclisi": [
            line(None, "Kampın ortasındaki büyük taş çemberin içinde harlı bir meclis ateşi yakılmış; duman gri gökyüzüne doğru yükselirken yüzlerce yorgun yüz ateşin etrafında toplanıyor. İlke ellerini havaya kaldırdığında mırıltılar kesiliyor, yalnızca rüzgârın ve nehrin sesi kalıyor."),
            line(None, "Halkın kararlılığı ve köprüye yürümek için göstereceği cesaret senin şimdiye kadar Drakmor'da bıraktığın izlerle ölçülüyor. Kimleri kurtardığın, kime el uzattığın ve kimin yüzüne kapıyı kapattığın bu kalabalığın gözünde tek tek canlanıyor."),
        ],
        "d6_s05_ittifak_karari": [
            line(None, "Meclis dağılırken karar saati tamamen gelip çatıyor; üç büyük kuvvet köprü başında yerini almak üzere harekete geçiyor. Lonca'nın zırhlı hatlarıyla kaba kuvvetle yürüyebilir, halkla omuz omuza barikata yüklenebilir ya da köprünün altındaki sarkan demir zincirlerden karanlığın içinden süzülebilirsin."),
            line(None, "Seçeceğin yol yalnızca senin değil, ardında yürüyeceklerin de kaderini çizecek. Bir yola adım attığında diğer kapılar tamamen kapanacak."),
        ],
        "d6_s06_vael_ordusu": [
            line(None, "Lonca ordugâhı çamurlu halk kampının aksine cetvelle çizilmiş gibi düzenli, kuru ve buz gibi soğuk. Vael siyah bezli çadırının önündeki harita masasında duruyor; önünde köprü kemerlerinin ve Kule duvarlarının çizimleri serili, etrafında yüzlerce demir göğüslüklü asker sessizce emir bekliyor."),
            line("Vael", "Demek mührü gerçekten getirmişsin. Her zamanki gibi akıllı davrandın. Şimdi köprüyü birlikte ezip geçelim; Kule'nin iç odasına ilk ben adım atacağım, senin payını kapıda teslim edeceğim."),
        ],
        "d6_s07_vael_niyeti": [
            line(None, "Köprü taarruzu borazan sesiyle başlıyor. İlk dalgada Vael'in zırhlı süvarileri müritlerden önce köprü ağzındaki silahsız halk kalabalığını çiğneyip geçiyor; çamurun içine düşen bedenler, kırılan mızraklar ve çocuk çığlıkları birbirine karışıyor. Vael'in yüzünde en ufak bir kıpırtı yok."),
            line("Vael", "Yanlış anlama; Taş'ı kırmak gibi bir derdim hiç olmadı. Taş'ın başına ben geçeceğim! Fısıltı Korusu kervanları bana vergi verecek, Drakmor'un bütün kaderi artık Lonca tartısında ölçülecek."),
        ],
        "d6_s08_vael_karari": [
            line(None, "Köprünün tam orta kemerinde Lonca'nın zırhlı safları köşeye sıkışmış halkın yaşlılarına ve çocuklarına bindiriyor; tahta korkuluklar çatırdıyor, nehire düşenlerin sesi rüzgârda boğuluyor."),
            line(None, "Kendi verdiğin onayın kanlı sonucuna bakarken göğsünde ağır bir taş büyüyor. Ya zincirlere atılıp bu kıyameti durduracak bir hamle yapacaksın ya da karmaşadan sıyrılıp karşı uca koşacaksın."),
        ],
        "d6_s09_halk_barikati": [
            line(None, "Kül Müritleri köprünün Kule ucunu dev kalaslar, sivri kazıklar ve kalın kemik zincirlerle örmüş; siperlerin ardında uzun mızraklılar ve okçular nişan almış bekliyor. Halk senin çevrende yarım halka oluyor; kimisinin elinde tırmık, kimisinin belinde eski av bıçağı var."),
            line("İlke", "Gözlerindeki ateşi görüyorum, yolcu. Ama bu insanlar sıradan asker değil; önünde senin kılıcını ve duruşunu görmezlerse bu mızrakların üstüne tek adım atamazlar."),
        ],
        "d6_s10_barikat_savunmasi": [
            line(None, "İlke işareti verdiği an ok yağmuru gri gökyüzünü çiziyor; ahşap kalaslara saplanan kara tüylü okların sesi kalp atışlarını bastırıyor. Halk geriden yüklenirken kalkan hattının tam ortasında yalnızca sen varsın."),
            line(None, "Savrulan her kılıç bir köylünün yaşam süresini uzatıyor, attığın her adım barikat zincirlerini biraz daha zorluyor. Hangi tarzınla hatları yarıp geçeceğini burada belirleyeceksin."),
        ],
        "d6_s11_barikat_sonrasi": [
            line(None, "Barikat kırılıp mürit hattı yarıldığında köprünün ucu nihayet açılıyor; ama yerdeki taşlar yaralılarla dolu. İlke çökmüş bir duvar taşının yanında elleri kan içinde, sargıları paylaşıyor."),
            line("İlke", "Biz kalanlarla bu gedikte bekleyip arkadan gelecek takviyeyi tutacağız. Kardeşin içeride seni bekliyor; durma, hemen kule avlusuna koş!"),
        ],
        "d6_s12_ucurum_zincirleri": [
            line(None, "Köprünün altında nehir, karanlık sisin dibinde görünmez olmuş; yalnızca çok aşağıda kayalara vuran suyun boğuk gürültüsü duyuluyor. Yıllar öncesinden kalma kalın demir zincirler köprü ayaklarından sarkıp rüzgârda birbirine çarpıyor."),
            line(None, "Zincirlerin döşediği karanlık hat doğrudan Siyah Kule'nin nehir seviyesindeki taş temellerine uzanıyor. Kimseye görünmeden karşıya geçmek için Vesk'in haritasını çıkarabilir, ellerinin maharetine güvenebilir ya da doğrudan demire asılabilirsin."),
        ],
        "d6_s13_firtina": [
            line(None, "Boşluğun tam ortasında zincirlere asılıyken vadi rüzgârı bir anda şiddetli bir dağ fırtınasına dönüyor. Zincirler kırbaç gibi savrulup taş duvarlara çarpıyor, buz gibi yağmur damlaları soğumuş parmaklarını uyuşturuyor."),
            line(None, "Altındaki karanlık boşluk nehir uğultusuyla seni aşağı çağırıyor; tutuşunu tazeleyip güçle tırmanabilir ya da gölgenle fırtınanın rüzgârına uyum sağlayarak geçebilirsin."),
        ],
        "d6_s14_kule_temelleri": [
            line(None, "Zincir hattının bittiği yerde rüzgârın yaladığı ıslak, siyah bir taş çıkıntıya çıkıyorsun. Kule temelinin karanlık duvarında yıllardır açılmamış gibi duran ağır meşe bir kapı var; sürgüsü nedense içeriden çoktan çekilmiş."),
            line(None, "Rüzgâr aralıktan içeri sızarak kule avlusunun seslerini ve çeşme şırıltısını kulağına taşıyor. Adımını sessizce ya da temel mühürlerini yoklayarak atabilirsin."),
        ],
        "d6_s14a_ortak_yol": [
            line(None, "Yıkık köprünün savaşı ve soğuk uçurumu arkanda kalıyor; Siyah Kule'nin avlu eşiğine yalnızca birkaç taş basamak uzaklıktasın. Bu son adımlarda Kül Köyü'nden beri verdiğin bütün sert kararların ağırlığı omuzlarına oturuyor."),
            line(None, "Rüzgâr ölü nehrin kireç ve kül kokusunu buraya kadar sürüklüyor. Avlunun kemerli kapısının iki yanında duran devasa taş figürler, yaklaşan ayak seslerini duyunca yavaşça başlarını sana doğru çeviriyor."),
        ],
        "d6_s14b_darya_yuzlesmesi": [
            line("Darya", "Dur bakalım, eşikten geçmeden önce yüzüme bak. Yalan söylemeden, kaçmadan tek bir cevap istiyorum: Kervan Kavşağı'ndan bu yana yol uğruna kaç insanı geride ölüme bıraktın?"),
            line("Darya", "Ben de bir zamanlar emir deyip bir köyü geride bıraktım, yolcu. Bir daha aynı küle basmayacağım, seninle olsam bile. Ya bu yaptığının ağırlığını anladığını göster ya da bu kapıda yolumuzu kesin olarak ayır."),
        ],
        "d6_s14c_avlu_nobeti": [
            line(None, "Kule avlusunun iç kemerinden çıkmadan hemen önce zemin taşları sarsılıyor ve iki kat boyundaki iki Taş Muhafızı birden uyanıyor; gözleri taş gibi kapalı ama kılıçlı kolları tam senin yönüne dönüyor. Çevrelerinde meşaleler tutan Başrahip müritleri halka kurmuş."),
            line(None, "Mira'nın beklediği kırık çeşme bu demir ve taş çemberinin hemen ardında görünüyor. Ya kılıcınla yarıp geçecek, ya gölge gibi halkanın içinden akacak, ya da kelimelerinle yol isteyeceksin."),
        ],
        "d6_s15_kule_avlusu": [
            line(None, "Avlu geniș, siyah kaygan taşlarla döşeli; rüzgârın topladığı beyaz küller kırık bir çeşmenin basamaklarında birikmiş. Tam çeşmenin kenarında sana tıpatıp benzeyen o kadın oturuyor; yüzündeki çatlak soldan sağa iniyor ama bu kez soğuk taşın üstünde net bir gölgesi var."),
            line("Mira", "Yedinci kez, kardeşim. Yine seni bu soğuk avlu taşlarına çekmeyi başardılar. Seni bu kaderden kurtarmak için kaçtım, izler bıraktım ama Taş ikimizi de yeniden çağırdı."),
        ],
        "d6_s16_mira_ile": [
            line(None, "Yanına yaklaştığında Mira bir anda dizlerinin üstüne çöküp soğuktan titreyen parmaklarıyla yüzünü kapatıyor. Sonra derin bir nefes alıp başını kaldırıyor; gözlerinde yıllardır kimseyle paylaşılmamış eski bir sırrın ağırlığı parlıyor."),
            line("Mira", "Küçükken ikimiz de aynı kemik işaretiyle doğduğumuzu hatırlıyor musun? Kule kehaneti bir yüzün çatlamasını şart koşmuştu. Seni korumak için o çatlak yüz olmayı ben seçtim."),
        ],
        "d6_s17_gecmisin_perdesi": [
            line(None, "Mira bileğinden tutup seni kuru çeşmenin çatlak mermerine oturtuyor; parmakları buz gibi ama kavrayışı sımsıkı. İlk kez Hüküm Taşı'nın en eski sırrını sesli söylüyor."),
            line("Mira", "Kendi yüzümü kırdığım gün Taş'ın çekirdeğinden kopan üç beyaz kemik kıymığı Drakmor'un dört bir yanına saçıldı. O parçalar yalnızca geçmişimiz değil; Kafes'in gerçek kilidini çözecek tek anahtar."),
        ],
        "d6_s18_parcalar": [
            line(None, "Mira avucunda tuttuğun kemik izlerine ve bütün yolculuk boyunca biriktirdiğin kanıtlara uzun uzun bakıyor. Gözlerinde altı gündür hiç görmediğin gerçek bir umut kıvılcımı tutuşuyor; belki de kırılmamış ilk anı bu."),
            line(None, "Yukarıdaki taş galeriden ağır adımların titreşimi gelirken önünüzde duran devasa iç kapının mandalı da kendi kendine sarsılmaya başlıyor."),
        ],
        "d6_s19_basrahip_baskini": [
            line(None, "Avlunun dış kapısı gürültüyle parçalanırcasına açılıyor. Başrahip, yanında zırhları taşla kaplı dev muhafızlarla birlikte içeri dalıyor; arkalarında kemik kılıçlı düzinelerce mürit yayılıyor. Kule'nin içeri açılan son ana kapısı da ağır ağır kapanmaya başlamış."),
            line("Başrahip", "Yedinci döngü son buluyor! Otuz altıncı, kaçışın bitti; Taş'ın sunağına kendi ayağınla dön!"),
        ],
        "d6_s20_yoldas_son_sinav": [
            line(None, "Kapanmakta olan taş kapının dar aralığının önünde yalnızca iki adım kalmış. Dışarıdan savrulan mızrakların arasında bir kişinin kapının ağır kilidini tutması gerek; ya sarsılmaz bir güven seni içeri çekecek ya da son bir güç sınavıyla eşiği aşacaksın."),
            line(None, "Taş bloklar birbirine yaklaşırken zaman daralıyor; her saniye kapıyı daha da daraltıyor."),
        ],
        "d6_s21_kapi_muhurlenir": [
            line(None, "Ağır granit kapı arkanızdan taş yuvaya oturmaya çalışıyor ama dışarıdaki müritlerin mızrakları son anda eşiğe dayanıyor. Dışarıdaki savaş çığlıkları kapanan taşın ardında giderek boğuluyor."),
            line("Mira", "Artık geri dönüş yolu kapandı, kardeşim. Sürgü mandalını düşür de tek yönümüz olan yukarı merdivenlere çıkalım."),
        ],
        "d6_s22_gun6_sonu": [
            line(None, "Kule merdivenlerinin altındaki küçük, kuytu sahanlıkta rüzgârsız bir sığınak buluyorsunuz. Yakılan küçük ateşin ışığı Mira'nın çatlak yanağında ve sağ kalanların yorgun yüzlerinde dans ediyor; dış dünyadan artık en ufak bir ses bile sızmıyor."),
            line("Mira", "Kader Zarı avucunda ateşin közünden bile sıcak atıyor. Yarın en tepede Hüküm Taşı'nın karşısında duracağız. Gerçekten hazır mısın?"),
        ],
    }
    patch_scene_dialogue(s, expansions)

    # 6. Gün Zar Yoğunluğu (Medyan 5-6) ve tek-seçenekli sahnelerin açılması:
    # 1) d6_s01_kirik_kopru_sabahi: 3 yoldaş stay + Mira notu stay + 3 zarlı geçiş (tüm profiller zar atar, 5. zorunlu zar!)
    s["d6_s01_kirik_kopru_sabahi"]["choices"] = [
        make_choice(
            "c01_darya_kopru",
            "Darya'nın köprünün önündeki üç orduyu süzmesini dinle.",
            next_scene_id="d6_s01_kirik_kopru_sabahi",
            stay_in_scene=True,
            required_flags=["yoldas_darya"],
            forbidden_flags=["darya_kopru_gordu"],
            set_flags=["darya_kopru_gordu"],
            response_dialogue=[
                line("Darya", "Lonca safları düzenli ama kalpsiz; halk ise düzensiz ama gözü kara. Bu köprüde bugün yalnız çelik değil, vicdan da kırılacak."),
                line(None, "Darya eliyle kılıcının kabzasını sıvazlarken gözlerini karşı kıyıdaki kule kapısından ayırmıyor."),
            ],
        ),
        make_choice(
            "c01_pip_kopru",
            "Pip'e kalasların altındaki kör geçiş noktalarını sor.",
            next_scene_id="d6_s01_kirik_kopru_sabahi",
            stay_in_scene=True,
            required_flags=["yoldas_pip"],
            forbidden_flags=["pip_kopru_gordu"],
            set_flags=["pip_kopru_gordu"],
            response_dialogue=[
                line("Pip", "Şu çürük iki kalası görüyor musun? Altındaki demir zincirler gece soğuğundan gevşemiş. Hızlı basarsan dayanır ama durursan nehre gidersin."),
                line(None, "Pip'in işareti sisin içindeki tehlikeli aralığı biraz daha netleştiriyor."),
            ],
        ),
        make_choice(
            "c01_marn_kopru",
            "Marn'ın haritasından eski köprü ayaklarının tarihini sor.",
            next_scene_id="d6_s01_kirik_kopru_sabahi",
            stay_in_scene=True,
            required_flags=["yoldas_marn"],
            forbidden_flags=["marn_kopru_gordu"],
            set_flags=["marn_kopru_gordu"],
            response_dialogue=[
                line("Marn", "Kırık Köprü son kırk yılda iki kez yıkılmış ama Kule'ye giden her kafile aynı ayakları yeniden yamamış. İnanç bile taştan inatçı."),
                line(None, "Marn gözlüğünü sis damlalarından silip halk kampının ateşlerini işaret ediyor."),
            ],
        ),
        make_choice(
            "c01_mira_not_bak",
            "Mira'nın kömürle yazdığı son notu avucunda tutup kuleye bak.",
            next_scene_id="d6_s01_kirik_kopru_sabahi",
            stay_in_scene=True,
            required_flags=["mira_arsiv_notu"],
            forbidden_flags=["mira_kopru_anildi"],
            set_flags=["mira_kopru_anildi"],
            response_dialogue=[
                line(None, "Elinin içindeki kırışık notta hâlâ taze bir kan lekesi var; Mira o köprünün ucunda bütün bu karmaşanın içinde seni bekliyor."),
                line(None, "Soğuk nehir sisi biraz daha ağırlaşırken adımların kesinleşiyor."),
            ],
        ),
        make_choice(
            "c01_kampa_atik",
            "Yıkık kemerin kaygan kalaslarından sıçrayıp halk kampına atla.",
            requires_dice=True,
            dice_tag="survival",
            dice_outcomes=five_band(
                outcome("Çürük bir tahta ayağının altında kırılıyor; kenardaki halata tutunup kendini yukarı çekene dek dizin taşa çarpıyor.", "d6_s02_savas_kampi", stats={"health": -6}, set_flags=["kopru_ayak_burkuldu"]),
                outcome("Kalaslar soğuktan buz tutmuş; kayarken omzunu taşa vurup çamurlu kıyıya iniyorsun.", "d6_s02_savas_kampi", stats={"health": -3}),
                outcome("Dengeni koruyarak kırık taşların üstünden halk kampının siperlerine ulaşıyorsun.", "d6_s02_savas_kampi"),
                outcome("Doğru basamakları seçip neredeyse koşarak kamp meydanına varıyorsun; devriyeler yerini bile seçemiyor.", "d6_s02_savas_kampi", set_flags=["kopru_hizli_gecildi"]),
                outcome("Rüzgârı bile arkana alarak en sağlam taş kemerlerden uçarcasına geçiyorsun; yol üstünde düşmüş bir şans jetonu parlıyor.", "d6_s02_savas_kampi", stats={"fate_tokens": 1, "health": 4}, set_flags=["kopru_ustaca_gecildi"]),
            ),
        ),
        make_choice(
            "c01_kampa_sis",
            "Sabah sisinin yoğunluğunu siper alıp devriyelerin altından süzül.",
            requires_dice=True,
            dice_tag="stealth",
            dice_outcomes=five_band(
                outcome("Sisin bir anda açıldığı kemerde Lonca gözcüleri ok savuruyor; taşın ardına atlayana dek kolun sıyrılıyor.", "d6_s02_savas_kampi", stats={"health": -6}),
                outcome("Kaygan yosunların üstünde dengeni kaybedip suya yakın taşlara sürtünüyorsun.", "d6_s02_savas_kampi", stats={"health": -3}),
                outcome("Karanlık kemerin gölgesinden sessizce kayıp halk siperlerinin içine giriyorsun.", "d6_s02_savas_kampi"),
                outcome("Tek bir taş bile oynatmadan kampa süzülüyorsun; kimse nereden geldiğini anlamıyor.", "d6_s02_savas_kampi", set_flags=["kampa_golgeden_girildi"]),
                outcome("Sisin içinde hayalet gibi akıp gözcülerin hemen altındaki unutulmuş kemerden kampa çıkıyorsun.", "d6_s02_savas_kampi", stats={"fate_tokens": 1}, set_flags=["kampa_kusursuz_girildi"]),
            ),
        ),
        make_choice(
            "c01_kampa_gozlem",
            "Köprü taşlarındaki eski Mimar işaretlerini okuyarak sağlam geçidi bul.",
            requires_dice=True,
            dice_tag="lore",
            dice_outcomes=five_band(
                outcome("Yanlış okuduğun silik bir işaret seni gevşek taşlara sürüklüyor; bileğin kanayarak kıyıya atlıyorsun.", "d6_s02_savas_kampi", stats={"health": -5}),
                outcome("Sisin kalınlığı yazıların yarısını örtmüş; gecikerek de olsa kamp yoluna ulaşıyorsun.", "d6_s02_savas_kampi", stats={"thirst": -3}),
                outcome("Eski yön taşlarını çözüp güvenli kemer üzerinden halk kampının kenarına iniyorsun.", "d6_s02_savas_kampi"),
                outcome("İşaretlerin gösterdiği gizli taş çıkıntıyı buluyor ve kampa yara almadan ulaşıyorsun.", "d6_s02_savas_kampi", set_flags=["kopru_mimar_yolu"]),
                outcome("Mimar yazıtından köprünün kırılma noktasını bile çözüyorsun; İlke'ye ileteceğin hayati bilgi cebinde.", "d6_s02_savas_kampi", stats={"fate_tokens": 1}, set_flags=["kopru_sirri_cozuldu"]),
            ),
        ),
    ]

    # d6_s04_halk_meclisi yoldaş ve merhamet konuşmaları (stay)
    append_choices(
        s["d6_s04_halk_meclisi"],
        [
            make_choice(
                "c04_yoldas_konus",
                "Yoldaşından kalabalığa halkın neden direnmesi gerektiğini hatırlatmasını iste.",
                next_scene_id="d6_s04_halk_meclisi",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "meclis_yoldas_konustu"],
                set_flags=["meclis_yoldas_konustu"],
                response_dialogue=[
                    line(None, "Ateşin başında yoldaşının söylediği birkaç net cümle çamurun içindeki kalabalığın omuzlarını dikleştiriyor."),
                    line("İlke", "Duyduğunuz gibi: yalnız değiliz. Bugün bu köprü ya yıkılacak ya da bizi taşıyacak."),
                ],
            )
        ],
    )

    # d6_s06_vael_ordusu & d6_s08_vael_karari Lonca rotasına aksiyon zarları
    append_choices(
        s["d6_s06_vael_ordusu"],
        [
            make_choice(
                "c06_asker_nabzi",
                "Vael çadıra dönerken kıdemli askerlerin arasındaki huzursuzluğu yokla.",
                requires_dice=True,
                dice_tag="social",
                dice_outcomes=five_band(
                    outcome("Çavuşlar şüphelenip sözünü kesiyor; gergin itişmede kabzan göğsüne çarpıyor.", "d6_s07_vael_niyeti", stats={"health": -6}),
                    outcome("Askerler başını çevirip soğukça susuyor; yalnız yürümek zorundasın.", "d6_s07_vael_niyeti"),
                    outcome("Birkaç askerin Vael'in emrinden korktuğunu öğrenip safa katılıyorsun.", "d6_s07_vael_niyeti", set_flags=["lonca_catlagi_goruldu"]),
                    outcome("Kıdemli onbaşının halk kıyımına katılmamak için geri çekilmeye hazır olduğunu çözüyorsun.", "d6_s07_vael_niyeti", set_flags=["vael_ordusu_zayifladi"]),
                    outcome("Üç bölük komutanına gizli işaret verip köprü ortasında duraksamalarını sağlıyorsun.", "d6_s07_vael_niyeti", stats={"fate_tokens": 1}, set_flags=["vael_ordusu_zayifladi"]),
                ),
            )
        ],
    )

    # d6_s09_halk_barikati: tek seçenekten 4 seçeneğe çıkar (İlke + Yoldaş + Öncü Okçu zarı)
    append_choices(
        s["d6_s09_halk_barikati"],
        [
            make_choice(
                "c09_ilke_cephe",
                "İlke'ye barikatın en zayıf kalasının nerede olduğunu sor.",
                next_scene_id="d6_s09_halk_barikati",
                stay_in_scene=True,
                forbidden_flags=["barikat_zayif_yer_soruldu"],
                set_flags=["barikat_zayif_yer_soruldu"],
                response_dialogue=[
                    line("İlke", "Sağdaki kırık kemik zincirini görüyor musun? Bir önceki saldırıdan beri paslı çivisi gevşek duruyor. Yüklenirsen oradan dağılır."),
                    line(None, "Kalabalığın ön sırasına dönüp o zayıf zincire gözünü dikiyorsun."),
                ],
            ),
            make_choice(
                "c09_yoldas_oncu",
                "Yoldaşınla siper sırasındaki ilk hamleyi paylaş.",
                next_scene_id="d6_s09_halk_barikati",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "barikat_yoldas_plani"],
                set_flags=["barikat_yoldas_plani"],
                stat_changes={"health": 3},
                response_dialogue=[
                    line(None, "Kalkan ve hançer açısını birlikte ayarlıyorsunuz; sırtını kollayan biri olduğunu bilmek soluğunu yatıştırıyor."),
                    line(None, "Barikat kalabalığı ikinizin önüne baktığını görünce meşaleleri havaya kaldırıyor."),
                ],
            ),
        ],
    )

    # d6_s10_barikat_savunmasi: Kılıç / Taktik / Gölge zar seçenekleri
    append_choices(
        s["d6_s10_barikat_savunmasi"],
        [
            make_choice(
                "c10_sert_kabuk_hat",
                "Kılıç duruşunla ok yağmuruna göğüs gerip zincir kilidini parçala.",
                required_skills=["kilic_sert_kabuk"],
                requires_dice=True,
                dice_tag="combat",
                dice_outcomes=five_band(
                    outcome("Ağır darben zırhlı kalkanı yarıp geçse de bir ok omuz boşluğunu sıyırıyor.", "d6_s11_barikat_sonrasi", stats={"health": -8}),
                    outcome("Kemik zincir büyük bir çatırtıyla kopuyor; sarsıntıyla dizin taşa çarpıyor.", "d6_s11_barikat_sonrasi", stats={"health": -3}),
                    outcome("Sert Kabuk duruşunla mızrakları kırıyor ve halkın gedikten akmasını sağlıyorsun.", "d6_s11_barikat_sonrasi", set_flags=["barikat_kilicla_kirildi"]),
                    outcome("Okları tek kolunla savurup müritlerin ön hattını çökertiyorsun; halk neredeyse kayıpsız geçiyor.", "d6_s11_barikat_sonrasi", stats={"fate_tokens": 1}, set_flags=["barikat_mukemmel_kirildi"]),
                    outcome("Zincir halkasını tek vuruşta ikiye bölüp halkı zaferle taşıyorsun; saflarda tek yara yok.", "d6_s11_barikat_sonrasi", stats={"fate_tokens": 1, "health": 5}, set_flags=["barikat_mukemmel_kirildi"]),
                ),
            ),
            make_choice(
                "c10_siper_oyala",
                "Sis ve duman altında yan kalasların altından sızıp okçuları dağıt.",
                requires_dice=True,
                dice_tag="stealth",
                dice_outcomes=five_band(
                    outcome("Meşalelerden biri üstüne devriliyor; barikat kırılsa da yanık acısıyla geri sıçrıyorsun.", "d6_s11_barikat_sonrasi", stats={"health": -14}),
                    outcome("İki nöbetçinin kılıcından son anda kaçıyor, kalasları içeriden çözüyorsun.", "d6_s11_barikat_sonrasi", stats={"health": -7}),
                    outcome("Okçu platformunun desteğini devirip barikat kilidini arkadan açıyorsun.", "d6_s11_barikat_sonrasi"),
                    outcome("Müritler ne olduğunu anlayamadan sürgüyü indiriyorsun; halk sel gibi geçiyor.", "d6_s11_barikat_sonrasi", set_flags=["barikat_gizlice_acildi"]),
                    outcome("Sessizce iki muhafızı etkisiz bırakıp kalasları dışa deviriyorsun; şansın seninle.", "d6_s11_barikat_sonrasi", stats={"fate_tokens": 1}),
                ),
            ),
        ],
    )

    # d6_s11_barikat_sonrasi: Kanlı Azim yetenek kapısı
    append_choices(
        s["d6_s11_barikat_sonrasi"],
        [
            make_choice(
                "c11_kanli_azim",
                "Kanlı Azim direncinle yaralıların önünde dik dur; halka son cesareti ver.",
                next_scene_id="d6_s11_barikat_sonrasi",
                stay_in_scene=True,
                required_skills=["kilic_kanli_azim"],
                forbidden_flags=["barikat_kanli_azim"],
                stat_changes={"fate_tokens": 1, "health": 4},
                set_flags=["barikat_kanli_azim"],
                response_dialogue=[
                    line("İlke", "Şunca yaraya rağmen hâlâ demir gibi dik duruyorsun. Senin gözlerin sönmeden biz bu kapıyı bırakmayız."),
                    line(None, "Halkın kararlı uğultusu kule duvarlarına çarparken içinde yeni bir direnç uyanıyor."),
                ],
            )
        ],
    )

    # d6_s12_ucurum_zincirleri: Hileli Bilek yetenek seçeneği
    append_choices(
        s["d6_s12_ucurum_zincirleri"],
        [
            make_choice(
                "c12_hileli_bilek",
                "Hileli Bilek çevikliğinle emniyet düğümlerini bağlayıp hızlı inişe hazırlan.",
                next_scene_id="d6_s13_firtina",
                required_skills=["golge_hileli_bilek"],
                set_flags=["zincir_dugumu_atildi"],
                stat_changes={"fate_tokens": 1},
                response_dialogue=[
                    line(None, "Bileğinin seri hareketleriyle kaymaz bir kemik düğümü bağlayıp beline sabitliyorsun."),
                    line(None, "Fırtına aşağıda uğuldarkan ellerin taş gibi güven veriyor."),
                ],
            )
        ],
        before_last=False,
    )

    # d6_s14_kule_temelleri
    append_choices(
        s["d6_s14_kule_temelleri"],
        [
            make_choice(
                "c14_temel_run",
                "Temel kapısındaki eski Mimar oymalarını yokla.",
                next_scene_id="d6_s14_kule_temelleri",
                stay_in_scene=True,
                forbidden_flags=["temel_oymalari_goruldu"],
                set_flags=["temel_oymalari_goruldu"],
                response_dialogue=[
                    line(None, "Kapının kemerinde 'Yedinci kapı yalnızca kırılmak için vardır' yazısı silikleşmiş bir oyukta duruyor."),
                    line(None, "İçeriden sürgünün bilerek açık bırakıldığını fark etmek tüylerini ürpertiyor."),
                ],
            )
        ],
    )

    # d6_s15_kule_avlusu: ekstra ilerleme seçenekleri (into15 topolojisini korumak için self-loop stay yok!)
    s["d6_s15_kule_avlusu"]["choices"] = [
        c for c in s["d6_s15_kule_avlusu"]["choices"]
        if c["id"] not in ("c15_cesme_suyu", "c15_yoldas_mira")
    ]
    append_choices(
        s["d6_s15_kule_avlusu"],
        [
            make_choice(
                "c15_avlu_incele_yaklas",
                "Çeşmenin çevresindeki kül izini süzerek temkinli adımlarla Mira'ya yaklaş.",
                next_scene_id="d6_s16_mira_ile",
                set_flags=["mira_iz_bulundu", "mira_ile_bulusuldu", "avlu_golge_kontrol"],
                response_dialogue=[
                    line(None, "Kuru çeşmenin etrafına dökülmüş beyaz külün üstünde tek bir ayak izi var; Korudaki sanrının aksine karşındaki kadın etten ve kemikten."),
                    line("Mira", "Gözlerin hâlâ tuzak arıyor, değil mi? Yaklaş; burada yalnız ikimiz varız."),
                ],
            ),
            make_choice(
                "c15_yoldasla_yaklas",
                "Yoldaşının omzuna hafifçe dokunup işaret ver ve Mira'ya birlikte yürü.",
                next_scene_id="d6_s16_mira_ile",
                forbidden_flags=["yalniz_yolcu", "yoldas_kaybedildi"],
                set_flags=["mira_iz_bulundu", "mira_ile_bulusuldu", "yoldas_mira_tanidi"],
                response_dialogue=[
                    line(None, "Yoldaşın kadının yüzündeki çatlağa bakıp bir adım geriliyor: 'Tıpkı senin yüzün gibi... Gerçekten kardeşinmiş.'"),
                    line(None, "İkiniz Mira'nın beklediği kırık çeşmeye doğru yan yana yürüyorsunuz."),
                ],
            ),
        ],
    )
    append_choices(
        s["d6_s16_mira_ile"],
        [
            make_choice(
                "c16_avlu_cesme_bak",
                "Çeşme mermerinin üstündeki küllere ve sudaki yansımalara bak.",
                next_scene_id="d6_s16_mira_ile",
                stay_in_scene=True,
                forbidden_flags=["avlu_cesme_bakildi"],
                set_flags=["avlu_cesme_bakildi"],
                response_dialogue=[
                    line(None, "Taşın üzerindeki kararmış izler, Mira'nın senden günler önce burada sabahladığını gösteriyor."),
                    line("Mira", "Beklemek kolay değildi, kardeşim. Ama sonunda zaman bizi aynı çeşmeye getirdi."),
                ],
            ),
        ],
    )

    # d6_s18_parcalar: gercek_final_kilidi_acildi varsa c18_kapi zarsız özel çıkış kalır; yoksa zorunlu aksiyon zarları (ek 6. zar!)
    old_c18_kapi = [c for c in s["d6_s18_parcalar"]["choices"] if c["id"] == "c18_kapi"]
    s["d6_s18_parcalar"]["choices"] = old_c18_kapi + [
        make_choice(
            "c18_kapi_muhur_zar",
            "Kapıdaki taş kilidin dizilimini kırmak için Kader Zarı'nı yokla.",
            requires_dice=True,
            dice_tag="lore",
            dice_outcomes=five_band(
                outcome("Kilidin içinden fırlayan taş kıymığı parmaklarını çiziyor; gürültü avluda yankılanıyor.", "d6_s19_basrahip_baskini", stats={"health": -6}),
                outcome("Mekanizmayı tam çözemeden ağır bir kapı gıcırtısı dışarı ulaşıyor.", "d6_s19_basrahip_baskini", stats={"health": -2}),
                outcome("İç kilidin eski dişlisini düşürüp kapı aralığını açık tutmayı başarıyorsun.", "d6_s19_basrahip_baskini"),
                outcome("Taş kilidin ana pimi sessizce yuvasından kayıyor; Mira şaşkınlıkla nefesini tutuyor.", "d6_s19_basrahip_baskini", set_flags=["kapi_sessiz_acildi"]),
                outcome("Kule mimarisinin kalbindeki o gizli düğmeye basıyorsun; taş sürgü kolayca çekilirken bir jeton gibi güç toplanıyor.", "d6_s19_basrahip_baskini", stats={"fate_tokens": 1}, set_flags=["kapi_sessiz_acildi"]),
            ),
        ),
        make_choice(
            "c18_kapi_yuklen_zar",
            "Başrahip'in ayak sesleri yaklaşırken kapıyı omzunla zorlayıp arala.",
            requires_dice=True,
            dice_tag="combat",
            dice_outcomes=five_band(
                outcome("Ağır granit omzunu sarsıyor; kapı aralansa da keskin bir ağrı sol koluna yayılıyor.", "d6_s19_basrahip_baskini", stats={"health": -7}),
                outcome("Zorlu bir yüklenişle kapıyı yarım karış itiyorsun; nefes nefesesin.", "d6_s19_basrahip_baskini", stats={"health": -3}),
                outcome("Ağır kapı gürleyerek biraz daha açılıyor ve geçiş payı bırakıyor.", "d6_s19_basrahip_baskini"),
                outcome("Tek bir güçlü hamlede paslı demir sürgüyü büküp aralığı genişletiyorsun.", "d6_s19_basrahip_baskini", set_flags=["kapi_zorla_acildi"]),
                outcome("Menteşeyi yerinden oynatan vuruşla kapıyı ardına kadar açıyorsun; Mira hızla arkandan sıyrılıyor.", "d6_s19_basrahip_baskini", stats={"fate_tokens": 1}),
            ),
        ),
    ]

    # d6_s19_basrahip_baskini: diceOnly testinde -> 2 ekstra zarlı seçenek ekle
    append_choices(
        s["d6_s19_basrahip_baskini"],
        [
            make_choice(
                "c19_kilic_siper",
                "Muhafızların ilk mızraklarını kılıçla savuşturup Mira'nın önünü aç.",
                requires_dice=True,
                dice_tag="combat",
                dice_outcomes=five_band(
                    outcome("Taş muhafızın yumruğu böğrüne iniyor; yere yuvarlanıp son anda kapıya sürünüyorsun.", "d6_s20_yoldas_son_sinav", stats={"health": -14}),
                    outcome("İki kılıcı savuştururken kolun çiziliyor; Mira seni kolundan çekip eşiğe sürüklüyor.", "d6_s20_yoldas_son_sinav", stats={"health": -6}),
                    outcome("Kıvılcımlar saçan vuruşla muhafızı geriletip kapı aralığına ulaşıyorsun.", "d6_s20_yoldas_son_sinav"),
                    outcome("Öndeki muhafızın kalkanını yana savurup ikiniz için de temiz bir geçit açıyorsun.", "d6_s20_yoldas_son_sinav", set_flags=["baskinda_muhafiz_itildi"]),
                    outcome("Kusursuz bir hamleyle taşı çatlatıp muhafızı yere seriyorsun; eşiğe tek çizik olmadan ulaşıyorsun.", "d6_s20_yoldas_son_sinav", stats={"fate_tokens": 1}),
                ),
            ),
            make_choice(
                "c19_sis_siper",
                "Çeşmedeki külleri havaya savurup dumanın içinde eşiğe kay.",
                requires_dice=True,
                dice_tag="stealth",
                dice_outcomes=five_band(
                    outcome("Kül bulutu erken dağılıyor; arkandan gelen bir kesik sırtını yarıyor.", "d6_s20_yoldas_son_sinav", stats={"health": -13}),
                    outcome("Duman gözlerini yakıyor; sendeleyerek de olsa Mira'nın peşinden eşiğe düşüyorsun.", "d6_s20_yoldas_son_sinav", stats={"health": -5}),
                    outcome("Beyaz kül bulutu muhafızların yönünü şaşırtıyor ve kapanan kapıya yetişiyorsunuz.", "d6_s20_yoldas_son_sinav"),
                    outcome("Müritlerin kör olduğu o saniyede sessizce aralarından süzülüp eşiğe ulaşıyorsun.", "d6_s20_yoldas_son_sinav", set_flags=["kulle_sisle_atlatildi"]),
                    outcome("Gölge gibi süzülüp Başrahip'in iki adım önünden geçerek Mira'yı kapıya çekiyorsun.", "d6_s20_yoldas_son_sinav", stats={"fate_tokens": 1}),
                ),
            ),
        ],
    )

    # d6_s21_kapi_muhurlenir: kapı mühürleme aksiyon zarları (tüm koşulardan 1 zar burada!)
    s["d6_s21_kapi_muhurlenir"]["choices"] = [
        make_choice(
            "c21_esik_bak",
            "Kapanan dar aralıktan dışarıdaki fırtınaya son bir kez bak.",
            next_scene_id="d6_s21_kapi_muhurlenir",
            stay_in_scene=True,
            forbidden_flags=["esikten_son_bakis"],
            set_flags=["esikten_son_bakis"],
            response_dialogue=[
                line(None, "Karanlıkta uzanan yıkık köprüyü, sönmekte olan kamp ateşlerini ve sisin altındaki Drakmor'u son kez görüyorsun."),
                line("Mira", "Aşağısı artık bizsiz devam edecek. Şimdi şu mandalı düşürelim."),
            ],
        ),
        make_choice(
            "c21_mandal_dayan",
            "Dışarıdaki mızraklara yüklenip kapının sürgü taşını yerine indir.",
            requires_dice=True,
            dice_tag="survival",
            dice_outcomes=five_band(
                outcome("Taş sürgü elini sıkıştırıp kanatıyor; ama ağırlığınla mandal sonunda yerine kilitleniyor.", "d6_s22_gun6_sonu", stats={"health": -5}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Sarsılan kapı omuzlarını zorluyor; nefes nefese kaldığın an kilit gümleyerek oturuyor.", "d6_s22_gun6_sonu", stats={"health": -2}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Mızrak ucunu kenara itip ağır sürgü taşını sağlam bir gürültüyle kilitliyorsun.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Mandal tek hamlede yuvasına oturuyor; dışarıdaki gürültü bir anda derin bir sessizliğe gömülüyor.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi", "kapi_saglam_kilitlendi"]),
                outcome("Taş kilidin ikinci gizli kolunu da çeviriyorsun; artık Başrahip bile bu kapıyı kıramaz.", "d6_s22_gun6_sonu", stats={"fate_tokens": 1}, set_flags=["kule_kapisi_muhurlendi"]),
            ),
        ),
        make_choice(
            "c21_mandal_kilic",
            "Araya giren mızrak gövdelerini kılıcınla kesip kapıyı mühürle.",
            requires_dice=True,
            dice_tag="combat",
            dice_outcomes=five_band(
                outcome("Çelik kırılırken sıçrayan kıymık alnını çiziyor; ama kapı ardından kapanıyor.", "d6_s22_gun6_sonu", stats={"health": -5}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("İlk mızrağı kırıp ikinciyle itişirken kolun burkuluyor; taş yine de oturuyor.", "d6_s22_gun6_sonu", stats={"health": -2}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("İki hızlı darbeyle aralıktaki silahları biçip ağır sürgüyü düşürüyorsun.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Mızrağı tek vuruşta yarıp kilit taşını yerine oturtuyorsun; Mira rahat bir soluk alıyor.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Kapıyı mühürlerken dışarıda kırılan kemik silahın taşı zarına güç veriyor.", "d6_s22_gun6_sonu", stats={"fate_tokens": 1}, set_flags=["kule_kapisi_muhurlendi"]),
            ),
        ),
        make_choice(
            "c21_mandal_run",
            "Kapı kemerindeki eski kapatma rününü okuyup taşı kendiliğinden kitle.",
            requires_dice=True,
            dice_tag="lore",
            dice_outcomes=five_band(
                outcome("Rünün ters tepkisi parmaklarını buz gibi yakıyor ama sürgü yine de yuvasına çöküyor.", "d6_s22_gun6_sonu", stats={"health": -5}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Kelimeler yarım kalsa da kapı ağırlığıyla kapanıp mandalı sabitliyor.", "d6_s22_gun6_sonu", stats={"thirst": -3}, set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Eski kilitleme sözcüğünü söylediğinde sürgü taşı yumuşakça aşağı kayıp kapanıyor.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Rünler altın rengi yanıp sönüyor ve kapı hiç ses çıkarmadan demir gibi mühürleniyor.", "d6_s22_gun6_sonu", set_flags=["kule_kapisi_muhurlendi"]),
                outcome("Kadim mührün tam dizgesini uyandırıyorsun; duvarların eski gücü bile zarına akıyor.", "d6_s22_gun6_sonu", stats={"fate_tokens": 1, "health": 3}, set_flags=["kule_kapisi_muhurlendi"]),
            ),
        ),
    ]

    # d6_s22_gun6_sonu: Yoldaşla son gece konuşması
    append_choices(
        s["d6_s22_gun6_sonu"],
        [
            make_choice(
                "c22_yoldas_gece",
                "Son kamp ateşinin başında yoldaşının gözlerine bak.",
                next_scene_id="d6_s22_gun6_sonu",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "yoldas_son_gece_konusuldu"],
                set_flags=["yoldas_son_gece_konusuldu"],
                stat_changes={"health": 3},
                response_dialogue=[
                    line(None, "Yoldaşın elindeki silahı yanına koyup ateşin üstünde ellerini ısıtıyor: 'Yarın yukarı çıkınca geri adım yok. Ama sonuna kadar arkandayım.'"),
                    line("Mira", "Yanında böyle biri varken Taş bile sesini eskisi kadar kolay yükseltemez."),
                ],
            )
        ],
    )

    resp6 = {
        ("d6_s02_savas_kampi", "c02_devam"): [
            line(None, "Halk siperlerinin arasından geçip tedarik çadırlarının toplandığı yan meydana yürüyorsun."),
            line(None, "Köprüye hazırlanırken cebindekileri son kez gözden geçirme vakti."),
        ],
        ("d6_s03_ikmal_cadiri", "c03_devam"): [
            line("Dağar", "Hadi yolcu, meydandaki kalabalık çoktan toplandı. Söz sırası artık sende."),
            line(None, "Kamp meydanındaki büyük meclis ateşine doğru yürüyorsun."),
        ],
        ("d6_s04_halk_meclisi", "c04_merhamet"): [
            line(None, "Kurtardığın yaşlıların ve çocukların adlarını söylediğinde meydandaki tereddüt yerini kararlı bir uğultuya bırakıyor."),
            line("İlke", "Bu insanlara umudu sen geri verdin. Önümüzde yürürsen kimse geri dönmez!"),
        ],
        ("d6_s04_halk_meclisi", "c04_sevra"): [
            line(None, "Sevra'nın arka kapıyı açık tuttuğunu anlattığında kalabalıkta şaşkın bir sessizlik oluyor; içerideki duvarlar bile çatlamış demektir."),
            line("İlke", "İnançları sarsılmışsa şansımız iki kat artmış demektir. Hazırız!"),
        ],
        ("d6_s04_halk_meclisi", "c04_kuru"): [
            line(None, "Kısa, soğuk cümlelerle yalnızca saldırı planını sayıp ateş başından ayrılıyorsun; kalabalık başını sallasa da gözlerde tedirginlik kalıyor."),
            line(None, "Köprü başına doğru yürürken ittifak kararını netleştiriyorsun."),
        ],
        ("d6_s05_ittifak_karari", "c05_lonca"): [
            line(None, "Kalabalığın bakışlarını ardında bırakıp sağ yakadaki düzenli Lonca çadırlarına doğru yürüyorsun."),
            line(None, "Parlak demir miğferler iki yana açılıp seni Vael'in masasına çıkarıyor."),
        ],
        ("d6_s05_ittifak_karari", "c05_halk"): [
            line(None, "Halk kalabalığının en önüne geçip elindekini kaldırıyorsun; yüzlerce yorgun ses aynı anda arkanda yükseliyor."),
            line(None, "Köprünün ucundaki tahta barikatlara doğru topluca yürüyüş başlıyor."),
        ],
        ("d6_s05_ittifak_karari", "c05_halk_cilis"): [
            line(None, "Yorgun ve sayıca az kalabalığın önüne geçip temkinli adımlarla köprü girişine ilerliyorsun."),
            line(None, "Barikattan gelecek ilk ok yağmuruna karşı siper arıyorsun."),
        ],
        ("d6_s05_ittifak_karari", "c05_golge"): [
            line(None, "İki ordunun gürültüsünden uzaklaşıp köprü ayağının karanlık kenarından sarkan zincirlere doğru iniyorsun."),
            line(None, "Sisli boşluk hemen ayaklarının altında uğulduyor."),
        ],
        ("d6_s06_vael_ordusu", "c06_muhru_ver"): [
            line("Vael", "İşte gerçek bir ortak! Mührün yerini bulması Drakmor'da düzeni yeniden kuracak."),
            line(None, "Borazanlar öterken Vael'in askerleri köprünün ucuna doğru ağır adımlarla ilerlemeye başlıyor."),
        ],
        ("d6_s06_vael_ordusu", "c06_tut"): [
            line("Vael", "Demek hâlâ güvenini ölçüyorsun... Olsun, köprüde kimin haklı çıktığını ikimiz de göreceğiz."),
            line(None, "Mührü cebinde sıkı tutup Lonca saflarıyla birlikte köprüye adım atıyorsun."),
        ],
        ("d6_s07_vael_niyeti", "c07_karsi"): [
            line(None, "Vael'in sancağının önünde kılıcını çektiğinde hemen yakınındaki muhafız kalkanıyla göğsüne vuruyor ama sen geri çekilmiyorsun."),
            line("Vael", "Sen de o eski hayalperestler gibi çıktın! Yakalayın şunu!"),
        ],
        ("d6_s07_vael_niyeti", "c07_ortak"): [
            line("Vael", "Güç elinde tutanın hakkıdır. Al şu payını da köprünün kanlı karmaşasında ayak altında kalma."),
            line(None, "Altın kesesi kemerine ağır ağır otururken halkın çığlıkları kulaklarını dolduruyor."),
        ],
        ("d6_s08_vael_karari", "c08_gec"): [
            line(None, "Kargaşanın ve feryatların arasından başını çevirip köprü korkuluğunun kenarından sıyrılarak karşı uca atılıyorsun."),
            line(None, "Taş basamaklar biterken kule avlusunun eşiği hemen önünde beliriyor."),
        ],
        ("d6_s09_halk_barikati", "c09_ileri"): [
            line(None, "Ön safta öne çıktığında arkandaki tırpanlar ve meşaleler aynı anda kalkıyor; İlke hemen omzunun yanında."),
            line(None, "Barikat okçularının yay germe sesi duyulduğu an koşu başlıyor."),
        ],
        ("d6_s11_barikat_sonrasi", "c11_ilerle"): [
            line(None, "İlke ve ayaktaki gençlerin açtığı gedikten koşup barikat enkazını geride bırakıyorsun."),
            line(None, "Ölü nehrin kokusu yaklaşırken Kule'nin avlu eşiğine varıyorsun."),
        ],
        ("d6_s12_ucurum_zincirleri", "c12_harita"): [
            line(None, "Vesk'in bıraktığı şemaya göre en kalın ve paslanmamış demir hattı kolayca seçiyorsun."),
            line(None, "Rüzgâr uğuldarkan güvenli tutamaklara asılıp boşluğun üstüne sarkıyorsun."),
        ],
        ("d6_s12_ucurum_zincirleri", "c12_in"): [
            line(None, "Kalın demir halkalara iki elinle sıkıca tutunup köprü kemerinin altındaki karanlığa iniyorsun."),
            line(None, "Tam ortalara ulaştığında yukarıdan sert bir rüzgâr dalgası kopuyor."),
        ],
        ("d6_s14_kule_temelleri", "c14_gir"): [
            line(None, "Ağır meşe kapıyı santim santim aralayıp taş avluya giden dar koridora süzülüyorsun."),
            line(None, "İçerideki hava dışarıdaki fırtınanın aksine durgun ama gergin."),
        ],
        ("d6_s14a_ortak_yol", "c14a_darya_koru"): [
            line(None, "Darya'nın yolunu kesen dimdik duruşunun önünde adımların kendiliğinden yavaşlıyor; o geceyi ikiniz de unutmadınız."),
            line("Darya", "Konuşalım, yolcu. Bu yükle o avluya giremem."),
        ],
        ("d6_s14a_ortak_yol", "c14a_darya_vael"): [
            line(None, "Darya'nın bakışındaki öfkeyle karışık hayal kırıklığı Vael'in altınlarından daha ağır basıyor."),
            line("Darya", "Halk ezilirken yanında yürüdün... Şimdi yüzüme bak ve açıkla."),
        ],
        ("d6_s14a_ortak_yol", "c14a_devam"): [
            line(None, "Avlunun giriş kemerini aşıp kırık çeşmeye doğru ilerliyorsun; ama taşın üstündeki muhafızlar hareketleniyor."),
            line(None, "Mürit meşaleleri önünde yarım bir çember oluşturuyor."),
        ],
        ("d6_s14a_ortak_yol", "c14a_devam_yalniz"): [
            line(None, "Yalnız adımların taş avlunun eşiğinde yankılanıyor; soğuk rüzgâr meşaleleri titreştiriyor."),
            line(None, "Önündeki iki dev taş figür kılıçlarını kaldırarak yolunu kesiyor."),
        ],
        ("d6_s14b_darya_yuzlesmesi", "c14b_ozur"): [
            line("Darya", "Bedel ödemekten kaçmadın... Bu, eski komutanlarımın hiçbirinde görmediğim bir şey. Pekâlâ, yanındayım."),
            line(None, "Aranızdaki buz biraz çözülürken avlu kemerinin altındaki muhafızların sesi yaklaşıyor."),
        ],
        ("d6_s14b_darya_yuzlesmesi", "c14b_savun"): [
            line("Darya", "Benim yüzümdeki izleri boşuna taşımıyorum. Bu saatten sonra kılıcımı kendi vicdanıma saklıyorum."),
            line(None, "Darya arkasına bile bakmadan karanlık kemerlerin arasında gözden kayboluyor; avluya tek başına giriyorsun."),
        ],
        ("d6_s15_kule_avlusu", "c15_yaklas"): [
            line(None, "Kuru çeşmenin basamaklarını ağır adımlarla çıkıp karşındaki yüze bakıyorsun; kendi gözlerini görüyorsun."),
            line("Mira", "Sonunda gerçekten buradasın. Oturalım da bunca yılın perdesini kaldırayım."),
        ],
        ("d6_s16_mira_ile", "c16_devam"): [
            line(None, "Mira'nın buz gibi soğuk elini iki avucunun arasına alıp ısıtmaya çalışıyorsun."),
            line("Mira", "Sana daha önce kimsenin anlatamadığı o parçaları anlatmamın vakti geldi."),
        ],
        ("d6_s17_gecmisin_perdesi", "c17_kemikler"): [
            line(None, "Tespih tanesi, mürit kemiği ve çocuğun sakladığı beyaz parça mermerin üstünde bir araya geldiği an birbirine çekilip küçük bir anahtar biçimi alıyor."),
            line("Mira", "Üçü de burada... Bunlar gerçekten Taş'ın özünden kopmuş. Öyleyse hâlâ bir umudumuz var!"),
        ],
        ("d6_s17_gecmisin_perdesi", "c17_kemikler_kaide"): [
            line(None, "Manastırın heykel kaidesinden aldığın kemik de diğer ikisinin yanına dokunur dokunmaz aynı beyaz ışıkla birleşiyor."),
            line("Mira", "Üç parçayı yeniden bulmuşsun... Taş'ın kalbine giden mührü kırabiliriz!"),
        ],
        ("d6_s17_gecmisin_perdesi", "c17_eksik"): [
            line(None, "Çantandaki izleri önüne açıyorsun; Mira başını hafifçe eğip omuzlarına dokunuyor."),
            line("Mira", "Sorun değil, kardeşim. Eksik parçalarla bile taşa kadar yürümekten vazgeçmeyeceğiz."),
        ],
        ("d6_s18_parcalar", "c18_kapi"): [
            line("Mira", "Üç parçanın birleştiği bu anahtar Kafes'in gerçek kilidini çözecek. Şimdi şu baskından kurtulup yukarı çıkalım!"),
            line(None, "O an avlu kapısı gök gürültüsü gibi bir sesle parçalanıyor."),
        ],
        ("d6_s20_yoldas_son_sinav", "c20_sadik"): [
            line(None, "Yoldaşın ağır taş bloğa sırtını verip bir koluyla seni içeri çekerken dışarıdaki mızraklar taşta kırılıyor."),
            line(None, "İki kişi birlikte eşiği geçerken birbirinize tek kelimeyle teşekkür ediyorsunuz."),
        ],
        ("d6_s22_gun6_sonu", "c22_hazir"): [
            line("Mira", "Öyleyse yedinci şafak doğmadan biraz dinlen; yarın o küre ikimizi de tartacak."),
            line(None, "Ateş sönene dek sessizce gözlerini kapatıyorsun; yedinci günün kapısı açılıyor."),
        ],
        ("d6_s22_gun6_sonu", "c22_sessiz"): [
            line(None, "Sözcükler yetmediği için yalnızca közlerin küllenmesini izliyorsun; Mira elini dizinin üstüne bırakıyor."),
            line(None, "Gecenin ağır sessizliği dağılırken Kule'nin yedinci ve son günü başlıyor."),
        ],
    }
    add_responses(s, resp6)


# ==============================================================================
# 7. GÜN ZENGİNLEŞTİRMELERİ (Edebi derinlik + Yoldaş tutarlılığı + Kafes kuralı)
# ==============================================================================
def polish_day7(data):
    s = {sc["id"]: sc for sc in data["scenes"]}

    expansions = {
        "d7_s01_siyah_kule_ic": [
            line(None, "Siyah Kule'nin içi zamanın ve mekânın kendi üzerine kıvrıldığı soğuk bir sarmal. Taş merdivenler boşluğa açılıp yeniden kendi eksenine dönüyor; yüksek kemer pencerelerinden dışarıya baktığında Drakmor yerine başka çağların, kızıl ya da yıldızsız gökyüzü görünüyor."),
            line(None, "Kavisli duvarlar boyunca göz hizasında otuz beş taş maske sıralanmış: senden önce buraya tırmanan bütün yolcuların donmuş yüzleri. Hepsinin gözleri kapalı, hepsinin yüzünde aynı çatlak izi ve yüzlerinde sessiz bir bekleyiş var."),
            line("Mira", "Burada bastığın her taş bir hatıra taşır. Onlara takılıp kalma ama kim olduğunu da unutma. Yukarıya çıkan üç oda bizi bekliyor; her biri kendi yürüyüşümüzün yargısı."),
        ],
        "d7_s02_kul_yankisi": [
            line(None, "Merdivenin sonunda açılan ilk galeri, alevlerden geriye kalmış külden bir köy meydanına dönüşüyor. Yıkılmış ahşap çatılar, sessiz taş kuyu ve külden örülmüş donuk insanlar arasından tek bir kadın sesi yükseliyor."),
            line(None, "Ses bir an 'Gittin ve kurtardın' diye fısıldarken başka bir köşede 'Gittin ve arkana bile bakmadın' diye suçluyor. İlk gün Kül Köyü'nde verdiğin kararlar burada ses olup karşına dikiliyor."),
        ],
        "d7_s03_batak_yankisi": [
            line(None, "İkinci odada ayaklarınızın altına soğuk, koyu bir bataklık sisi yayılıyor; adımlarınız çamura basar gibi ağırlaşıyor. Sisin içinden Rahibe Sevra'nın duası ile Vesk'in titrek tereddüdü birbirine karışarak yankılanıyor."),
            line(None, "Uzak bir koridordan yanan şapelin çığlıkları yükselirken sis iki yana ayrılıyor; beşinci gün manastırda kırdığın ya da kurduğun bağlar şimdi seni taşıyacak ya da yoracak."),
        ],
        "d7_s04_sehir_yankisi": [
            line(None, "Üçüncü oda altın rengi bir ışık ve kulak tırmalayan kalabalık uğultusuyla karşılıyor seni. Kervan Kavşağı'nın pazar bağırışları, Vael'in soğuk tartı sesi ve yol boyunca sana eşlik eden gölgelerin fısıltıları duvarlardan geri sekiyor."),
            line(None, "Burada kimin sözünde durduğun, altını mı yoksa dostluğu mu seçtiğin ve hangi yaralıyı omuzladığın tek tek tartılıyor. Terazi dengeye geldiğinde merdiven kapısı açılıyor."),
        ],
        "d7_s05_tas_muhafizi": [
            line(None, "Son sahanlığa vardığında merdivenlerin önüne iki kat boyunda, siyah granitten oyulmuş devasa bir savaşçı dikiliyor. Taş miğferinin altında gözleri kapalı ama başı avucundaki zarın sıcaklığını izler gibi tam sana çevrili."),
            line(None, "Bu Başrahip'in ruhunu bağladığı ölümsüz taş gövde; her nefes alışında sahanlığın zemini çatırdayıp aşağıya ince tozlar dökülüyor."),
            line("Taş Muhafızı", "Otuz altıncı... Yukarıya giden tek bir adım daha atmayacaksın. Çatlak yüzün borcu burada ödenmeli."),
        ],
        "d7_s06_basrahip_yolu": [
            line(None, "Muhafız hamleni engelleyemiyor ama siyah zırhlı gövde hâlâ merdivenin kalbini kapatıyor. Başrahip'in sesi bu kez doğrudan taş zırhın göğsünden bir kuyu gibi yankılanıyor."),
            line(None, "Karşındaki bu eski yolcuyu alt etmenin üç yolu seçiliyor: zırhını kırarak gücüyle baş etmek, kemik bağlarını kesip dayanağını kesmek ya da unutulan gerçek adını okuyup iradesini kırmak."),
        ],
        "d7_s07_kilic_yolu": [
            line(None, "Demirin taşa her vuruşunda karanlık sahanlık kıpkırmızı kıvılcımlarla aydınlanıyor. Dev taş kolların savurduğu her darbe kemiklerini sarsıyor ama çatlakların arasından ilk sızan beyaz ışık da görünüyor."),
        ],
        "d7_s08_golge_yolu": [
            line(None, "Taş muhafızın omuzlarına bağlanmış kalın kemik zincirleri devasa gövdeyi ayakta tutuyor. Sütunların ve merdiven gölgelerinin arasından dolaşıp bu bağları kesmenin yolunu arıyorsun."),
        ],
        "d7_s09_ad_yolu": [
            line(None, "Bir zamanlar Drakmor'a ilk adımını atan İlk Yolcu'nun yüzyıllar içinde silinen gerçek adı kule rüzgârında titriyor. Bu unvanların ardındaki gerçek ismi seslendirdiğinde taşın içindeki kibir çatlayabilir."),
        ],
        "d7_s10_basrahip_son_nefes": [
            line(None, "Devasa taş zırh gürleyerek dizlerinin üstüne çöküyor; içindeki eski iskelet ve siyah küller çatlaklardan dökülüp dağılıyor. Ses bir an için o korkunç otoritesini tamamen yitirip titrek, çok yaşlı bir insan fısıltısına dönüyor."),
            line("Başrahip", "Beni... kurtardın mı, yoksa kendin için yer mi açtın? Ben de bir zamanlar bu kuleyi kırıp herkesi kurtaracağımı sanırdım, yolcu. Zirveye çık... ve bana benzeme."),
        ],
        "d7_s11_zirve_merdiveni": [
            line(None, "Son sarmal merdiven, Kule'nin damını tutan açık gökyüzüne doğru yükseliyor. Adımların ağırlaşırken Mira'nın yüzünün kireç gibi solduğunu, çatlağın içindeki ince çizgiden yorgunluğun sızdığını görüyorsun."),
            line(None, "Her basamakta kulenin ağırlığı sanki ikinizin omuzlarına biniyor. Biraz nefeslenip yarasını sarmak ya da son gücünüzle basamakları tırmanmak elinde."),
        ],
        "d7_s11b_merdiven_cokusu": [
            line(None, "En üst sahanlıktan iki basamak kala taş merdiven keskin bir çatırtıyla yarılarak boşluğa göçüyor; aşağıdaki karanlık kuyu rüzgârla uğulduyor. Mira son anda korkuluk demirine tutunup gözlerini sana dikiyor."),
            line(None, "Altında tutunacak hiçbir basamak kalmamış; ya boşluğun üstünden sıçrayacak ya da sarkan halatla kendinizi zirve eşiğine çekeceksin."),
        ],
        "d7_s12_hukum_salonu": [
            line(None, "Zirve kapısı açıldığında tavanı gökyüzüne açık, dairesel bir salonla karşılaşıyorsun. Duvarlar yerine yüksek kemerler ve her kemerde kırık aynalardan kesilmiş otuz altı büyük levha var; hepsi senin yorgun siluetini farklı açılardan yansıtıyor."),
            line(None, "Salonun tam merkezindeki sunağın üstünde havada ağır ağır dönen gri, ışık sızdırmaz bir küre duruyor: Hüküm Taşı. Yüzeyindeki sayısız çizginin içinde yalnızca tek bir küçük yüz boş ve çatlak."),
            line("Hüküm Taşı", "Hoş geldin, Otuz Altıncı. Uzun yol bitti. Şimdi eksik kalan son yüzü yerine bırak."),
        ],
        "d7_s13_tas_konusur": [
            line(None, "Hüküm Taşı'nın sesi dudaksız, kulaksız bir yankı gibi kafatasının tam içinde çınlıyor; bütün duvarlar sözcüklerle titreşiyor."),
            line("Hüküm Taşı", "Yedi gün boyu yaptığın seçimler bu salonun tartısında toplandı. Bir kişiyi kurban edip döngüyü sürdür ki Drakmor ayakta kalsın. Kardeşin senin yerine geldi; ama son hüküm daima zarı atana aittir."),
        ],
        "d7_s14_miranin_son_sozu": [
            line(None, "Mira sunağın iki adım berisinde duruyor; çatlak yüzü dönen Taş'ın gümüş ışığında neredeyse saydam görünüyor. Göğsünden derin bir nefes alıp elindeki küçük izi sana uzatıyor."),
            line("Mira", "Bu benim değil, senin kararın olacak. Artık arkanda saklanmayacağım. Taş'ın karşısına yalnız çık ya da son kez sesimi duy."),
        ],
        "d7_s15_yoldasin_son_sozu": [
            line(None, "Merdivenden son olarak seninle birlikte çıkan gölge sunağın ışığında duraklıyor. Yedi gün boyunca birlikte geçtiğiniz ölümler ve ateşlerden sonra şimdi söylenecek son tek bir söz kalmış."),
        ],
        "d7_s16_sunak_tepkisi": [
            line(None, "Sunağın siyah taş eşiğine yaklaştığın an cebindeki ve avucundaki her işaret aynı anda kıpırdanıyor. Kader Zarı ışıl ışıl yanarken, topladığın parçalar havadaki kürenin dönüşünü yavaşlatıyor."),
        ],
        "d7_s17_son_karar": [
            line(None, "Salon derin bir sessizliğe bürünüyor. Mira gözlerini kırpmadan sana bakıyor, bugüne dek attığın her adım ve taşıdığın her iz taş zeminde son şeklini alıyor; dönen küre kararını bekliyor."),
            line("Kendi Sesin", "Önünde dört ayrı hüküm yolu açılıyor. Biri yalnızca geçmişinin ve cesaretinin iziyle senin olacak."),
        ],
        "d7_s18_kafes_sinavi": [
            line(None, "Birleştirdiğin üç kemik kıymığını ve rün bilgisini havadaki küreye yönelttiğin an taş sunak çatlamaya başlıyor. Kafes kımıldıyor; dışarıdaki sis duvarı ilk kez yarılmak üzere titriyor."),
        ],
        "d7_s19_irade_sinavi": [
            line(None, "Kule Maskesi ve kalbindeki merhamet izi tek bir çizgide birleşiyor. Zarını değil, kendi çıplak iradeni ve Drakmor'da kurtardığın bütün hayatları Hüküm Taşı'nın önüne koyuyorsun."),
        ],
    }
    patch_scene_dialogue(s, expansions)

    # d7_s22* son satırındaki tasarım notu cümlesini edebi kapanışla değiştir
    for eid in (
        "d7_s22_ending_peaceful_return",
        "d7_s22d_ending_peaceful_return",
        "d7_s22p_ending_peaceful_return",
        "d7_s22m_ending_peaceful_return",
    ):
        if eid in s and s[eid]["dialogue"]:
            last = s[eid]["dialogue"][-1]
            last["text"] = last["text"].replace(
                "Huzurlu, acı-tatlı, kesin bir kapanış.",
                "Rüzgâr ilk kez hiçbir isim çağırmadan, yalnızca yağmurun ve taze toprağın kokusunu taşıyor.",
            )

    # d7_s17 / c17_kafes_run: yoldas_sadik varken görünmesin ki c17_kafes_sadik ile çakışmasın
    for c in s["d7_s17_son_karar"]["choices"]:
        if c["id"] == "c17_kafes_run":
            c["forbidden_flags"] = ["yoldas_sadik"]

    # Tek seçenekli d7_s01 ve d7_s12 sahneleri + Kılıç/Gölge skill gate'leri
    append_choices(
        s["d7_s01_siyah_kule_ic"],
        [
            make_choice(
                "c01_maskelere_bak",
                "Duvar nişindeki donmuş otuz beş taş yüze yakından bak.",
                next_scene_id="d7_s01_siyah_kule_ic",
                stay_in_scene=True,
                forbidden_flags=["kule_maskeleri_goruldu"],
                set_flags=["kule_maskeleri_goruldu"],
                response_dialogue=[
                    line(None, "En sondan bir önceki taş maskenin yanağında taze bir çizgi var; kiminin gözü korkuyla açılmış, kiminin dudakları dua eder gibi aralanmış."),
                    line("Mira", "Hepsi burada tek başına kırıldı. Biz en azından birbirimizi hatırlayarak çıkıyoruz."),
                ],
            ),
            make_choice(
                "c01_yoldas_kule",
                "Yoldaşınla sarmal merdivenlerin yönünü yokla.",
                next_scene_id="d7_s01_siyah_kule_ic",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "yoldas_kule_icinde_konustu"],
                set_flags=["yoldas_kule_icinde_konustu"],
                response_dialogue=[
                    line(None, "Pencere oyuğundan dışarı bakan yoldaşın ürperiyor: 'Burası Drakmor'un gökyüzü değil. Aşağıdan yukarısı görünmüyor.'"),
                    line(None, "Birlikte taş korkuluğa tutunup ilk yankı odasına doğru çıkmaya hazırlanıyorsunuz."),
                ],
            ),
            make_choice(
                "c01_nefes_topla",
                "Mira'nın elini sıkıp adımlarını ölçerek tırmanışa başla.",
                next_scene_id="d7_s02_kul_yankisi",
                stat_changes={"health": 3},
                set_flags=["kule_esik_sakin"],
                response_dialogue=[
                    line("Mira", "Soluklanman güzel; yukarıdaki odalar acele eden zihinleri hemen tuzağa düşürür."),
                    line(None, "İlk basamağı sakinlikle aşarken duvarlar bir köy meydanının dumanlı görüntüsüne açılıyor."),
                ],
            ),
        ],
    )

    append_choices(
        s["d7_s07_kilic_yolu"],
        [
            make_choice(
                "c07_sert_kabuk",
                "Sert Kabuk darbelerinle taş zırhın göğüs eklemini zarsız parçala.",
                next_scene_id="d7_s10_basrahip_son_nefes",
                required_skills=["kilic_sert_kabuk"],
                set_flags=["basrahip_kilic_yolu"],
                stat_changes={"fate_tokens": 1},
                response_dialogue=[
                    line(None, "Altı günlük savaşın öğrettiği taş kıran darbe doğrudan zırhın eklemine iniyor; siyah granit gürleyerek dağılıyor."),
                    line(None, "Dev beden çökerken içindeki eski ses insan gibi kesik kesik soluk almaya başlıyor."),
                ],
            )
        ],
    )

    append_choices(
        s["d7_s08_golge_yolu"],
        [
            make_choice(
                "c08_golge_yuruyusu",
                "Gölge Yürüyüşü hızıyla kemik zincirleri tek nefeste kesip boşalt.",
                next_scene_id="d7_s10_basrahip_son_nefes",
                required_skills=["golge_golge_yuruyusu"],
                set_flags=["basrahip_golge_yolu"],
                stat_changes={"fate_tokens": 1},
                response_dialogue=[
                    line(None, "Karanlık sütunların arasından tek bir sese bile yol açmadan akıyor, taş gövdeyi tutan üç kemik zinciri birden biçiyorsun."),
                    line(None, "Dayanağı kesilen dev savaşçı sessiz bir gölge yığınına dönerek yere yığılıyor."),
                ],
            )
        ],
    )

    append_choices(
        s["d7_s12_hukum_salonu"],
        [
            make_choice(
                "c12_ayna_bak",
                "Salonu çeviren otuz altı kırık aynadaki kendi yüzlerine yakından bak.",
                next_scene_id="d7_s12_hukum_salonu",
                stay_in_scene=True,
                forbidden_flags=["salon_aynalar_goruldu"],
                set_flags=["salon_aynalar_goruldu"],
                response_dialogue=[
                    line(None, "Her aynada farklı bir yorgunluk, farklı bir kılıç yarası ama aynı inatçı bakış görünüyor; biri hariç: son ayna şimdilik tamamen boş."),
                    line("Hüküm Taşı", "Otuz altıncı ayna henüz biçim almadı. Son çizgiyi kendin çek."),
                ],
            ),
            make_choice(
                "c12_yoldas_salon",
                "Yoldaşınla havada dönen Hüküm Taşı'nın ışığına bak.",
                next_scene_id="d7_s12_hukum_salonu",
                stay_in_scene=True,
                forbidden_flags=["yalniz_yolcu", "yoldas_salon_konustu"],
                set_flags=["yoldas_salon_konustu"],
                response_dialogue=[
                    line(None, "Yoldaşın kemerindeki silaha uzanıp sonra duraklıyor: 'Bunu çelik kesmez. Ama ne yaparsan yap yanında duracağım.'"),
                    line(None, "İki adım ötede kürenin uğultusu kulaklarını dolduruyor."),
                ],
            ),
            make_choice(
                "c12_zari_kaldir",
                "Avucundaki Kader Zarı'nı Hüküm Taşı'na doğru kaldırarak sunağa yürü.",
                next_scene_id="d7_s13_tas_konusur",
                set_flags=["zar_tasa_kaldirildi"],
                response_dialogue=[
                    line(None, "Zar havada dönen dev küreye yaklaştıkça kendi kendine yükselip ısınmaya başlıyor; aralarında görünmez bir tel geriliyor."),
                    line("Hüküm Taşı", "Parçam bana geri geldi. Şimdi hükmü dinle."),
                ],
            ),
        ],
    )

    # 7. Gün ilerleyen seçimlere response_dialogue (c17_feda, c17_dongu, c19b_final_*, c19b_yedek HARIÇ!)
    resp7 = {
        ("d7_s01_siyah_kule_ic", "c01_yuru"): [
            line(None, "Sarmal basamakların taş soğuğuna basa basa ilk yankı odasının açıldığı eşiğe varıyorsun."),
            line(None, "Arkadaki kapı kapandığı an taş duvarlar yanmış ahşap kokusuna bürünüyor."),
        ],
        ("d7_s02_kul_yankisi", "c02_koy_tilda"): [
            line(None, "Tilda'ya uzattığın o sıcak ekmeğin anısı külden sesleri bastırıyor; avucunda parlak bir şans kıvılcımı toplanıyor."),
            line(None, "Birinci eşiği pişmanlık duymadan geçip sisli odaya giriyorsun."),
        ],
        ("d7_s02_kul_yankisi", "c02_koy_garrik"): [
            line(None, "Köprüde elinden tuttuğun yaşlı marangozun duası külden figürleri dağıtıyor; şansın yükseliyor."),
            line(None, "Köy yankısı sessizliğe gömülürken bataklık sisi önünü sarıyor."),
        ],
        ("d7_s02_kul_yankisi", "c02_koy_terk"): [
            line(None, "Nehrin kıyısında bıraktığın çığlık odanın duvarlarına çarpıp soğuk bir sancı gibi göğsüne iniyor."),
            line(None, "Ağırlaşan adımlarla ikinci yankı odasına geçiyorsun."),
        ],
        ("d7_s02_kul_yankisi", "c02_koy_tilda_terk"): [
            line(None, "Aç kalan bir kadının bakışları külden siluetin içinden sana dikiliyor; göğsündeki yara sızlıyor."),
            line(None, "Yankı sönüp yerini bataklığın boğucu kokusuna bırakıyor."),
        ],
        ("d7_s02_kul_yankisi", "c02_merhamet"): [
            line(None, "Karanlık ormandan çıkardığın çocukların sesi köy meydanındaki acıyı dengeliyor; zihnin berraklaşıyor."),
            line(None, "İkinci odaya daha güçlü bir yürekle adım atıyorsun."),
        ],
        ("d7_s02_kul_yankisi", "c02_gaddar"): [
            line(None, "Ormanda bıraktığın zincirlerin sesi kulağında çınlarken soğuk bir ürperti gücünü kırıyor."),
            line(None, "Suskunluğu bozmadan ikinci kapıdan geçiyorsun."),
        ],
        ("d7_s02_kul_yankisi", "c02_gec"): [
            line(None, "Ne suçlamalara ne övgülere bakıp dumanın arasından dosdoğru ikinci kapıya yürüyorsun."),
            line(None, "Ayak seslerin yakında çamurlu sise karışıyor."),
        ],
        ("d7_s03_batak_yankisi", "c03_sevra"): [
            line(None, "Sevra'nın arka kapıyı açık tutan fedakârlığı bataklığın ağır sisini ikiye bölüyor; zarına bir ışık daha ekleniyor."),
            line(None, "Son yankı odasının altın parıltısı ilerde beliriyor."),
        ],
        ("d7_s03_batak_yankisi", "c03_vesk"): [
            line(None, "Vesk'in karanlıkta uzattığı demir anahtarın hatırası yorgun bedenine ince bir teselli veriyor."),
            line(None, "Bataklık uğultusu geride kalıp şehrin kalabalığına dönüşüyor."),
        ],
        ("d7_s03_batak_yankisi", "c03_gec"): [
            line(None, "İki eski sesin yankısını ardında bırakıp boğucu sisin içinden üçüncü odaya geçiyorsun."),
            line(None, "Altın ışıklı pazar uğultusu birden kulaklarını dolduruyor."),
        ],
        ("d7_s04_sehir_yankisi", "c04_sadik"): [
            line(None, "Ateşin başında, köprüde ve kapıda seni bırakmayan yoldaşının sadakati teraziyi lehine çeviriyor."),
            line(None, "Altın uğultu dağılırken önünde Başrahip'in taş muhafızı beliriyor."),
        ],
        ("d7_s04_sehir_yankisi", "c04_vael"): [
            line(None, "Vael'in kibirli tartısına baş kaldırdığın anın gururu içini ısıtıyor; yorgunluğun bir parça siliniyor."),
            line(None, "Üçüncü kapının ardından ağır granit adımları duyulmaya başlıyor."),
        ],
        ("d7_s04_sehir_yankisi", "c04_gec"): [
            line(None, "Pazarın gürültüsüne aldırmadan taş merdivenin son düzlüğüne çıkıyorsun."),
            line(None, "Dev bir taş gölge önünde yükselip yolu tamamen kesiyor."),
        ],
        ("d7_s06_basrahip_yolu", "c06_kilic"): [
            line(None, "Kılıcının kabzasını iki elinle kavrayıp taş zırhın göğsüne doğru öne atılıyorsun."),
            line(None, "Çeliğin kayaya çarpmasıyla etrafa kıvılcımlar saçılmaya başlıyor."),
        ],
        ("d7_s06_basrahip_yolu", "c06_golge"): [
            line(None, "Gözlerini taşın devasa kılıcından kaçırıp omuz eklemlerini bağlayan kemik zincirlere odaklıyorsun."),
            line(None, "Karanlık sütunların arasından dolaşmaya başlıyorsun."),
        ],
        ("d7_s06_basrahip_yolu", "c06_ad"): [
            line(None, "Kılıç sallamak yerine nefesini toplayıp taş zırhın ardındaki unutulmuş isme seslenmeye hazırlanıyorsun."),
            line(None, "Sahanlıktaki rüzgâr kelimelerinin önüne seriliyor."),
        ],
        ("d7_s07_kilic_yolu", "c07_darya"): [
            line("Darya", "Sağ eklemine vur, ben sol ayağını düşürüyorum! O koca taş şimdi inecek!"),
            line(None, "İki kılıcın aynı anda vurduğu gövde bir çatırtıyla yarılıp devriliyor."),
        ],
        ("d7_s08_golge_yolu", "c08_pip"): [
            line("Pip", "Alt zinciri tutma, kancayı açtım bile! Şimdi yukarısını kopar!"),
            line(None, "Pip'in hızlı parmakları kilitleri düşürürken taş zırh sarsılarak çöküyor."),
        ],
        ("d7_s08_golge_yolu", "c08_maymuncuk"): [
            line(None, "Maymuncuk Yadigârı kemik zincirlerin ortasındaki gizli mandalı ses çıkarmadan açıyor; kolların gücü bir anda boşalıyor."),
            line(None, "Dev gövde sahanlığa gök gürültüsü gibi iniyor."),
        ],
        ("d7_s09_ad_yolu", "c09_marn"): [
            line("Marn", "Arşivdeki kırık tablette yazıyordu: Adın Arven'di! Taş'ı ilk kuran sendin, unutma!"),
            line(None, "O silik isim yankılandığı an taş zırh buz gibi çatlayıp dökülmeye başlıyor."),
        ],
        ("d7_s09_ad_yolu", "c09_sevra"): [
            line(None, "Sevra'nın kulaklarına fısıldadığı o yasak ilk yolcu adını taş zırhın yüzüne haykırıyorsun."),
            line(None, "Koca gövde adını duyunca dizlerinin üstüne çöküp dağılıyor."),
        ],
        ("d7_s09_ad_yolu", "c09_run"): [
            line(None, "Zırhın göğsüne kazınmış silik Mimar rünlerini çözüp gerçek adını sesli söylüyorsun."),
            line(None, "Kendi adı taş gövdeden ağır geliyor ve eski yolcu nihayet yere iniyor."),
        ],
        ("d7_s10_basrahip_son_nefes", "c10_gec"): [
            line(None, "Toz olan taş enkazının arasından son merdivene yöneliyorsun; zirve rüzgârı şimdiden yüzüne çarpıyor."),
            line(None, "Mira soluk soluğa yanında tırmanmaya devam ediyor."),
        ],
        ("d7_s11_zirve_merdiveni", "c11_cik"): [
            line(None, "Yukarıdaki açık gökyüzünün aydınlığı sızarken son basamaklara adım atıyorsunuz."),
            line(None, "Tam o sırada ayaklarınızın altındaki yaşlı granit birden ikiye yarılıyor."),
        ],
        ("d7_s14_miranin_son_sozu", "c14_yoldas_darya"): [
            line("Mira", "Kılıcı seninle birlikte buraya kadar yürütmüş; onun da son sözünü duymayı hak ediyorsun."),
            line(None, "Sunak ışığı Darya'nın zırhındaki eski izlere vururken ona doğru dönüyorsun."),
        ],
        ("d7_s14_miranin_son_sozu", "c14_yoldas_pip"): [
            line("Mira", "Bu küçük hırsız en kilitli kapıdan bile senin için geçti. Son bir kez dinle onu."),
            line(None, "Pip sunağın kenarından başını kaldırıp gülümsüyor."),
        ],
        ("d7_s14_miranin_son_sozu", "c14_yoldas_marn"): [
            line("Mira", "Bütün yalanları geride bırakıp gerçeği defterine yazmış. Son sözünü duy."),
            line(None, "Marn gözlüklerini çıkarıp dönen Taş'a doğru bakıyor."),
        ],
        ("d7_s14_miranin_son_sozu", "c14_sunaga"): [
            line("Mira", "Bu yolun başından beri tek başınaydın, şimdi tek başına hükmü ver. Senin yanındayım."),
            line(None, "Sunağın siyah eşiğine doğru yalnız ama kararlı adımlarla yürüyorsun."),
        ],
        ("d7_s15_yoldasin_son_sozu", "c15_ilerle"): [
            line(None, "Yoldaşınla kısa bir baş selamıyla anlaşıp Hüküm Taşı'nın soğuk sunağına yaklaşıyorsun."),
            line(None, "Cebindeki bütün işaretler sunağın ışığında titremeye başlıyor."),
        ],
        ("d7_s16_sunak_tepkisi", "c16_ilerle"): [
            line(None, "Bütün yol boyu topladığın hatıralar, yaralar ve tanıklıklarla son karar noktasının eşiğinde duruyorsun."),
            line(None, "Dönen kürenin sesi şimdi bütün salonu dolduruyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur"): [
            line(None, "Taş Maske ve kardeşinden kalan kemik tespih parçası sunağa koyulur koyulmaz küre sarsılıyor; merhametin iradenle birleşiyor."),
            line(None, "Hüküm Taşı son bir irade sınavı için kendi ışığını üzerine doğrultuyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur_gunluk"): [
            line(None, "Kendi yazdığın günlükle Taş Maske sunağa indiğinde geçmiş döngünün zinciri çözülmeye başlıyor."),
            line(None, "Küre son iradeni tartmak üzere dönmeyi yavaşlatıyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur_kemik"): [
            line(None, "Kül Müridinin sakladığı beyaz kemik parçasıyla Taş Maske sunağa temas ettiği an eski hüküm halkası sarsılıyor."),
            line(None, "Küre kendi iradeni ispatlaman için son ışığını üzerine tutuyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur_cocuk"): [
            line(None, "Masum bir elin sakladığı o küçük kemik izi merhametinle birleşip Taş'ın soğuk yüzeyini eritiyor."),
            line(None, "Dönen küre yavaşlayıp son irade sınavını önüne açıyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur_parsomen"): [
            line(None, "Batık Şapel'den çıkardığın eski parşömenle Taş Maske birleşince unutulan bütün yeminler çözülüyor."),
            line(None, "Son eşiği aşmak için iradeni Taş'ın önüne koyuyorsun."),
        ],
        ("d7_s17_son_karar", "c17_huzur_arsiv"): [
            line(None, "Arşiv tabletlerinden çözdüğün kadim gerçekle Taş Maske sunağı aydınlatıyor; döngünün büyüsü dağılmaya başlıyor."),
            line(None, "Küre kendi sonunu görmek için son irade sınavını başlatıyor."),
        ],
        ("d7_s17_son_karar", "c17_huzur_kaide"): [
            line(None, "Otuz altıncı heykelin kaidesinden aldığın parça sunaktaki yerini bulduğu an taş çatırdıyor."),
            line(None, "Artık yalnızca kendi iradeni kanıtlayıp Drakmor'u özgür bırakmak kalıyor."),
        ],
        ("d7_s17_son_karar", "c17_kafes_sadik"): [
            line(None, "Sadık yoldaşın ve Mira'nın birleşen kemik anahtarı Taş'ın arkasına saklanmış gerçek Kafes'i aydınlatıyor."),
            line(None, "Üçünüz birlikte bu laneti yalnız kapatmaya değil, tamamen kırmaya yürüyorsunuz."),
        ],
        ("d7_s17_son_karar", "c17_kafes_run"): [
            line(None, "İrfan rün bilginle kemik anahtarı birleştirdiğin an Hüküm Taşı'nın arkasındaki Mimar kilidi görünür oluyor."),
            line(None, "Kader Zarı elinde bambaşka bir ışığa bürünürken Kafes sınavına giriyorsun."),
        ],
    }
    add_responses(s, resp7)


EXTRA_LINES = {
    # Day 4 tamamlamaları (ortalama >= 88w)
    "d4_s01_fisilti_korusu": line(None, "Yüksek ağaç tepelerinden süzülen nemli serinlik omuzlarına çökerken ormanın derinlerinden neredeyse duyulmayan bir hışırtı yaklaşıyor. Yosun tutmuş taş sınır taşları artık ardında kaldı; bundan sonra bastığın her adım korunun kendi hafızasına yazılacak."),
    "d4_s02_eski_kamp_izi": line(None, "Külün kenarındaki toprağa sinmiş keskin katran ve ıslak yün kokusu hâlâ taze; kampı terk eden kişi gece olmadan buradan yalnızca birkaç saat önce ayrılmış olmalı. Ağaçların arasındaki sessizlik bile cevabı gizliyor gibi ağırlaşıyor."),
    "d4_s04_hafiza_ayrimi": line(None, "İki patikanın arasındaki yosunlu taşta derin tırnak izleri gibi çizikler seçiliyor; sanki daha önceki yolcular burada uzun süre duraksayıp karar verememiş. Rüzgâr iki yönden de farklı bir koku getiriyor: soldan yanık demir ve is, sağdan ise soğuk mağara toprağı."),
    "d4_s06_miranin_esyalari": line(None, "Kuru yaprakların altından yükselen küf ve balmumu kokusu, haftalarca süren yalnız bir nöbetin izini taşıyor. Haritanın kenarındaki kömür izleri Mira'nın ellerinin geceler boyu soğuktan titrediğini ele veriyor; yine de her çizgi özenle tamamlanmış."),
    "d4_s07_miranin_suretinde": line(None, "Soluk yeşil ışık mağara duvarlarındaki kök liflerini damarlar gibi aydınlatıyor. Karşındaki yüz her nefeste biraz daha netleşirken kendi zihnindeki eski anılarla ormanın oynadığı yankılar birbirine karışıyor; elini uzatmadan önce gerçeği ayırmak zorundasın."),
    "d4_s11_konvoy_izi": line(None, "Çamurda sürüklenen zincir halkalarının bıraktığı izler yer yer keskinleşip kızıl lekelere karışıyor. Alçak dalların arasından sızan duman artık yalnızca ateşten değil, korkuyla tutulan soluklardan yükseliyor."),
    "d4_s12_konvoy_kampi": line(None, "Meşale alevlerinin titreşen halkasında zırhların soğuk parıltısı ve tutsakların yorgun omuzları seçiliyor. Kül Müritleri nöbeti ağır bir alışkanlıkla sürdürüyor; dikkatini tek bir hataya bile bırakmamak için her hareketi tartıyorsun."),
    "d4_s13_konvoya_baskin": line(None, "Alevlerin çıtırtısı korunun uğultusunu bastırırken demir kelepçelerin soğuk şakırtısı geceyi deliyor. Sabaha kalan son saatlerde yapacağın her hamle, zincire vurulmuş bu insanların yarınını çizecek."),
    "d4_s14_zincirlerin_kirilmasi": line(None, "Yıkılan kamp ateşinin etrafında nihayet korku yerine ince bir şaşkınlık ve derin soluklar dolaşıyor. Özgür kalan eller bileklerindeki demir yaralarını yoklarken hepsi gözlerini senin kararlı duruşuna çeviriyor."),
    "d4_s15_yasli_tas_ustasi": line(None, "Halvard konuşurken kırık koluna rağmen sesi taş ustası çekici kadar sert ve tok çıkıyor. Gözlerinin derininde yıllarca manastırın alt mahzenlerinde gördüğü şeylerin karanlık gölgesi hiç silinmeden duruyor."),
    "d4_s16_konvoyun_son_gecesi": line(None, "Ağaç dalları arasında ağarmaya başlayan gökyüzü, önündeki gecenin sona erdiğini haber veriyor. Halvard son kez ocağın küllerini ayağıyla örtüp karanlığın içinden batı patikasına doğru yöneliyor."),
    "d4_s17_spor_batagi": line(None, "Ayaklarının altında ezilen çürük yosunlar her adımda soğuk su fışkırtıyor. Zehirli yeşil sis göz kapaklarına ağır bir perde gibi inerken yerdeki eski zırhın göğsündeki kesiklere bakmaktan kendini alamıyorsun."),
    "d4_s18_yoldas_ikilemi": line(None, "Çatlayan kuru dallar alevin ortasında kısa kıvılcımlar saçarken ormanın derinlerinden gece kuşu bile ötmüyor. Bu sessiz bekleyişte herkesin taşıdığı sır ateşin sıcağıyla yüzeye çıkmak üzere."),
    "d4_s19_darya_eski_birlik": line(None, "Ateşin közleri hafifçe çökerken ikinizin arasındaki sessizlik geçmişin bütün küllerini de beraberinde getiriyor. Korunun soğuk rüzgârı kararını duymak için soluğunu tutmuş gibi bekler."),
    "d4_s20_kemik_kokleri": line(None, "Beyaz köklerin arasındaki karanlıktan yükselen reçine ve eski toprak kokusu başını döndürüyor. Dalların her hareketinde orman zemini hafifçe uğulduyor; bu yaratığı aşmadan geçide adım atamayacaksın."),
    "d4_s21_kokun_bedeli": line(None, "Yeşil damardan sızan ışık yavaşça sönerken bütün ormanın üzerindeki ağır sis tabakası da ilk kez inceliyor. Kırılan beyaz köklerin kokusu hâlâ keskin ama tehdit artık ardında kalmış."),
    "d4_s22_koru_biter": line(None, "Ağaç gölgelerinden tamamen çıkıp açık havaya bastığında rüzgâr saçlarını ve pelerinini savuruyor. Uzaktaki siyah kaya sırtının ardında yaklaşan büyük hesaplaşmanın soğuğu şimdiden yüzüne çarpıyor."),
    "d4_s22b_ucurum_gecidi": line(None, "Uçurumun dibinden yukarı çarpan serin su serpintisi çürük köprü halatlarının üzerinde incecik buz kristalleri bırakmış. Her adımını ölçmeden karşı kıyıya geçmeye kalkmak doğrudan karanlık sulara davetiye çıkarmak olur."),
    "d4_s23_elden_veda": line(None, "Kör ozanın kemik lavtasından çıkan her yavaş nota, geçip geldiğin korunun bütün ağırlığını hafifleterek havaya karışıyor. Sözleri bittiğinde tepedeki manastır yoluna doğru ilk kez daha net görerek bakıyorsun."),
    "d4_s24_manastirin_golgesi": line(None, "Sarp taşların gölgesinde beklerken rüzgâr manastırın kemik ocaklarından gelen keskin yanık kokusunu burnuna getiriyor. Aşağıdaki pelerinli siluetler her virajda meşalelerini yakıp yukarıyı yokluyor."),
    "d4_s24b_devriye_pusu": line(None, "Soğuk taş duvar sırtını keserken üç mürit kılıçlarını öne uzatıp aralarındaki mesafeyi kapatıyor. Dağ ayazında soluğun beyaz bir buhara dönüşürken ani ve keskin bir tepki vermen şart."),
    "d4_s25_dag_gecidi_yolu": line(None, "Kar çizgisinin üstünde esen sert rüzgâr kulaklarında uğuldarken donmuş kayaların arasında tutunacak çıkıntı bile zor bulunuyor. Eski kamp kalıntısı, senden önce burada soluklanan birinin hâlâ umut taşıdığını hatırlatıyor."),
    "d4_s26_gun4_sonu": line(None, "Közlerin turuncu ışıltısı yüzünü ısıtırken sırtındaki yorgunluk biraz olsun çözülüyor. Yarın kara duvarların ardına adım attığında artık geri dönüşü olmayan büyük yüzleşmeye girmiş olacaksın."),
    # Day 5 tamamlamaları (ortalama >= 90w)
    "d5_s01_kul_yamaci": line(None, "Dağ yamacının soğuk rüzgârı Dağar'ın branda bezini döverken katırın ayakları donmuş taşlara sürtünüyor. Aşağıda geride bıraktığın geçit sis içinde kaybolmuş; yukarıda ise yalnızca Kül Manastırı'nın sivri siyah burçları görünüyor."),
    "d5_s02_manastir_gozlem": line(None, "Yüksek duvarların diplerinde nöbet değiştiren müritlerin adımları rüzgâra karışıyor. Kulelerin tepesindeki tüten kemik ocakları gri gökyüzünü karartırken içeri sızabileceğin en zayıf noktayı sabırla tartıyorsun."),
    "d5_s03_baca_girisi": line(None, "Kurumla sıvanmış taşların arasından gelen boğuk ateş uğultusu ciğerlerini daraltıyor. Aşağıda kürek sallayan gölgelere görünmeden dar dik bacayı aşabilirsen kimsenin beklemediği yerden avluya inebilirsin."),
    "d5_s04_hacilar_kapisi": line(None, "Başlarını öne eğmiş hacıların yüzlerinde korkuyla karışık yorgun bir teslimiyet var. Kemik tespih sesleri taş avludan yankılanırken nöbetçilerin keskin gözleri sıradaki en küçük sendelemeyi bile kolluyor."),
    "d5_s05_sarnic_girisi": line(None, "Demir parmaklıkların ardından sızan buz gibi rutubet elindeki feneri bile söndürecek kadar keskin. Altından akan eski su yolunun sessizliği, üstteki kalabalık avlunun tam aksine neredeyse tamamen ıssız görünüyor."),
    "d5_s06_manastir_avlusu": line(None, "Kuru çeşmenin çatlak taşlarına konan küller her rüzgârda ince bir bulut gibi havalanıyor. Kalabalık içinde herkes başını eğip işine devam etse de bazı yorgun gözler gizlice hareketlerini izliyor."),
    "d5_s07_revir": line(None, "Uzun koğuşun dip köşesinde ateşi yükselen bir çocuk sayıklarken yaşlı bir hasta soğuk taş duvara yaslanıp derin derin öksürüyor. Yelda yorgun elleriyle temiz bezleri sırayla suya bastırıp ateş düşürmeye çabalıyor."),
    "d5_s08_vesk_bulusmasi": line(None, "Koridorun ucundan gelen ayak sesleri duvarlarda yankılanırken Vesk gölgenin içine biraz daha çekiliyor. Parmaklarının arasında sıktığı pirinç anahtar soğuk meşale ışığında mat bir parıltı veriyor."),
    "d5_s09_sevra_kapisi": line(None, "Kuru mumun cılız ışığında odanın taş köşelerindeki eski Kefe yazıtları belli belirsiz seçiliyor. Sevra hiç kıpırdamadan otururken omuzlarındaki yıllanmış yük bütün odayı ağır bir sessizlikle dolduruyor."),
    "d5_s10_sevra_yuzlesme": line(None, "Odadaki tek sandalye gıcırdarken Sevra gözlerini gözlerinden hiç ayırmıyor; acısı öfkesinden çok daha eski. Yanlış tek bir kelime bütün köprüleri yakmaya, doğru tek bir hatıra ise taş duvarları indirmeye yeter."),
    "d5_s11_sevra_muttefik": line(None, "Sevra çocukluk tespihini eline bırakırken parmaklarının ucunda yıllardır tutulmuş bir titreme hissediyorsun. Artık bu karanlık manastırın içinde yalnız yürümüyor, içeriye uzanan gerçek bir destek taşıyorsun."),
    "d5_s11b_sevra_krizi": line(None, "Dışarıdaki taş kemerlerden koşarak yaklaşan nöbetçi çizmelerinin sesi yaklaşıyor. Odanın dar eşiğinde hem Sevra'nın kalkan elini aşmak hem de alarm yayılmadan aşağıya inmek zorundasın."),
    "d5_s12_arsiv_inis": line(None, "Yerin derinliklerinden yüzüne vuran soğuk taş kokusu nefesini kesiyor. Her basamakta yukarıdaki çanların gürültüsü azalıyor ama duvara kazınmış rakamların sessiz tehdidi giderek büyüyor."),
    "d5_s13_arsiv_koridoru": line(None, "Rafların arasındaki koridor karanlığın içinde neredeyse sonsuzmuş gibi uzanıyor. Kimi tabletlerin üstüne kuruyup kalmış kırmızı balmumu damlaları, eski araştırmacıların da buraya gizlice indiğini gösteriyor."),
    "d5_s14_tablet_salonu": line(None, "Uzun taş masanın kenarındaki boş kandiller yüzyıllardır söndürülmüş gibi kararmış duruyor. Tabletlerde kazılı olan her rakamın arkasında bir köyün, bir çocuğun ve yarım bırakılmış bir hayatın soğuk kaydı yatıyor."),
    "d5_s15_heykel_odasi": line(None, "Otuz beş taş figürün yarım daire halinde çevrelediği odada kendi ayak sesin bile yankı yapmaya çekiniyor gibi boğuk çıkıyor. Her heykelin yüzündeki çatlak izi kendi kaderine tutulmuş soğuk birer ayna gibi duruyor."),
    "d5_s16_ilk_muhur_odasi": line(None, "Siyah obsidyen levhanın üzerinde parlayan beyaz rün çizgileri, odanın penceresiz karanlığında soluk yıldızlar gibi titreşiyor. Bu üç sütunlu düzeni çözen kişi yalnızca kilidi değil, bütün Drakmor'un saklanan kaderini de görecek."),
    "d5_s17_vael_muhru": line(None, "Kadife bezin kenarından taşan pirinç kabartmada Lonca'nın soğuk terazi simgesi işlenmiş. Bu küçük nesne dışarıdaki üç ordunun dengesini bile değiştirebilecek kadar ağır bir yetki taşıyor."),
    "d5_s18_miranin_mesaji": line(None, "Taze kan lekesi taş çerçeveye ince bir yol çizmiş; parmak uçların duvarı yokladığında taş soğuğunun altında hâlâ yakıcı bir kararlılık seziyorsun. Mira bu karanlık merdivenlerden tek başına yukarı kaçmayı başarmış."),
    "d5_s19_alarm": line(None, "Üç kulenin aynı anda çalan tunç çanları göğsünün kafesinde yankılanıyor. Avludaki yüzlerce meşalenin alevleri yükselirken kör Başrahip asasını taşa vurup nöbetçi halkasını daraltmaya başlıyor."),
    "d5_s20_kul_icinde_kacis": line(None, "Duman bulutu gözlerini yaşartsa da koridorun sonundaki kemerli merdiven açıklığını hayal meyal seçebiliyorsun. Alevlerin sıcağı ensende patlarken kaçacak tek yön ileri doğru yarıp çıkmak."),
    "d5_s21_catilar": line(None, "Kiremitlerin altındaki ahşap kirişler yer yer yanmaya başladığından çatının eğimi tehlikeli biçimde ısınıyor. Rüzgâr dumanı doğrudan yüzüne savururken karşı dama atlamak dışında hiçbir şansın yok."),
    "d5_s22_sevranin_kapisi": line(None, "Demir kapının paslı menteşeleri dışarıdan vuran dağ fırtınasıyla hafifçe inliyor. Birkaç adım ötede merdiven taşlarına çarpan zırh sesleri giderek hızlanıyor; kararını verip o ağır kolu indirmelisin."),
    "d5_s23_manastir_disi": line(None, "Ayaz yanaklarını yakıp geçerken sırtındaki eski yaralar soğukta yeniden sızlıyor. Aşağıda parlayan nehir suyu, nihayet manastırın taş duvarlarından uzaklaşabildiğinin tek gerçek kanıtı gibi uzanıyor."),
    "d5_s24_yamac": line(None, "Kırık Köprü'nün altındaki dere taşları döverek akarken karşı kıyıdaki devasa kulenin siyah gölgesi neredeyse bütün vadiyi kaplıyor. Altıncı günde aşacağın son büyük eşik tam bu nehrin üstünde bekliyor."),
    "d5_s25_gun5_sonu": line(None, "Köprü kemerinin altındaki ateş dumanını suyun uğultusu yutuyor. Uzaktan gelen tek tük nöbetçi sesleri rüzgârla dağılırken sırtını soğuk taşa dayayıp ertesi sabahın büyük geçişine hazırlanıyorsun."),
    # Day 6 tamamlamaları (ortalama >= 90w)
    "d6_s01_kirik_kopru_sabahi": line(None, "Nehrin buz gibi suları çökmüş sütunların çevresinde beyaz köpükler çıkarıyor. Çürük kalasların altından sarkan demir halkalar fırtına kalıntısı rüzgârla birbirine çarpıp soğuk çanlar gibi çınlıyor."),
    "d6_s02_savas_kampi": line(None, "Kamp ateşlerinden yükselen ince dumanlar halkın yırtık pelerinlerine siniyor. Herkesin yüzünde açlıktan ve uzun yoldan kalan yorgunluk var ama hiçbiri kule kapısından gözlerini ayırmıyor; artık geri adım atacak yerleri kalmamış."),
    "d6_s03_ikmal_cadiri": line(None, "Dağar tezgâhının yanındaki ıslak sandıkları tek tek kontrol ederken yorgun katırının yularını da sıkıca bağlamış. Soğuk nehir rüzgârı çadır bezini yelken gibi sertçe şişiriyor; buradan ayrılan hiç kimsenin kavşak pazarına geri dönmeyeceğini ikiniz de çok iyi biliyorsunuz."),
    "d6_s04_halk_meclisi": line(None, "Ateş çemberinin içinde saçları ağarmış yaşlı kadınlardan genç demirci çıraklarına kadar yüzlerce insan başlarını öne eğip konuşmanı bekliyor. Soğuk çamurun ortasında vereceğin sözler onların kırılgan cesaretini ya çelikleştirecek ya da büsbütün dağıtacak."),
    "d6_s05_ittifak_karari": line(None, "Üç tarafın savaş sancakları köprü başında soğuk rüzgârla dalgalanmaya başlamışken kararının geri döndürülemez ağırlığını omuzlarında duyuyorsun. Hangi geçidi tutarsan tut, köprünün öbür ucunda seni aynı karanlık avlu bekliyor olacak."),
    "d6_s06_vael_ordusu": line(None, "Çadırın dışındaki kalkan duvarı yağlı taşlar kadar düzgün ve ruhsuz görünüyor. Vael'in masasında dizilmiş gümüş tartılar ve mühür kalıpları, burada insanların değil yalnızca kâr ve güç hesaplarının konuşulduğunu acımasızca gösteriyor."),
    "d6_s07_vael_niyeti": line(None, "Köprü tahtalarının altında ezilen çığlıklar azgın nehrin uğultusunu bile bastırıyor. Vael kımıldamayan soğukkanlı bakışlarıyla halkın dağılışını izlerken elindeki mührün nasıl bir tiranlığa kapı açtığını acı biçimde görüyorsun."),
    "d6_s08_vael_karari": line(None, "Demir zırhlı süvariler köprü korkuluğuna dayanan silahsız insanları acımasızca geriye iterken eski kalaslar büyük bir çatırtıyla eğiliyor. Vael'in ihanetine boyun eğip kenardan geçmek ya da o zincirleri parçalayıp kanı durdurmak kendi elinde."),
    "d6_s09_halk_barikati": line(None, "Kül Müritleri barikat mazgallarının ardından kemik uçlu mızraklarını öne uzatmış, tek bir gedik bile bırakmamak için omuz omuza dizilmiş. Arkandaki yorgun kalabalığın nefesi senin en öndeki bir tek adımına kilitlenmiş durumda."),
    "d6_s10_barikat_savunmasi": line(None, "Kırılan çam kalası parçaları ve taşlara çarpıp seken kara tüylü ok uçları dört bir yanında uçuşuyor. Arkandaki çaresiz insanlar son cesaretlerini kaybetmesin diye sendelemeye bile hakkın yok; bu barikat kırılmadan Siyah Kule'nin eşiğine varamazsın."),
    "d6_s11_barikat_sonrasi": line(None, "Yıkılan kalasların ve kırılan zincirlerin arasından soğuk nehir rüzgârı eserken yaralıların boğuk iniltileri köprü taşlarına yayılıyor. İlke kalan sağlam birkaç genci hemen gedik ağzına diziyor; sana kalan tek görev vakit kaybetmeden içeri girip kardeşini bulmak."),
    "d6_s12_ucurum_zincirleri": line(None, "Aşağıdan yükselen siyah nehir sesi derin uçurum boşluğunda yankılanıp duruyor. Paslı demir halkaların üstündeki kırağı parmak uçlarını buz gibi yakarken rüzgâr en sağlam tutuşları bile savurup sarsmaya başlamış."),
    "d6_s13_firtina": line(None, "Karanlık bulutlardan boşalan buzlu yağmur sağanağı sarkan demir zincirleri yağ gibi kayganlaştırmış. Aşağıdaki karanlığa bakarsan başın dönecek, ellerini bir an gevşetirsen sulara düşeceksin; yalnızca yukarıya ve kule duvarına odaklanmalısın."),
    "d6_s14_kule_temelleri": line(None, "Islak taş çıkıntının üstünde soluklanırken yukarıdan gelen savaş gürültüsü ve köprü çığlıkları kulenin kalın duvarlarıyla kesiliyor. Önündeki açık sürgünün arkasında yıllardır kimsenin izinsiz adım atmadığı o ağır ve sessiz avlu bekliyor."),
    "d6_s14a_ortak_yol": line(None, "Her iki tarafta dikilen devasa taş nöbetçilerin soğuk gölgeleri avlu zeminine karanlık sütunlar gibi düşüyor. Yol boyunca geride bıraktığın insanların ve verdiğin sözlerin ağır hesabı tam bu eşikte önüne çıkmak üzere."),
    "d6_s14b_darya_yuzlesmesi": line(None, "Avlu rüzgârı aranızdan sertçe eserken Darya elini kılıcından çekip doğrudan gözlerinin içine bakıyor; yıllar önce yaktığı köyün izi sesinde hâlâ diri. İhanetle merhamet arasındaki o son çizgi tam burada çekilecek."),
    "d6_s14c_avlu_nobeti": line(None, "Taş muhafızların ağır zırhları hareket ederken zemindeki eski mozaikler çatırdayıp kırılıyor. Müritlerin meşaleleri rüzgârda savrulurken çeşmenin yanındaki tanıdık siluete ulaşmak için önündeki karanlık demir halkayı aşmak zorundasın."),
    "d6_s15_kule_avlusu": line(None, "Kuru çeşmenin çevresindeki kırık taşlarda ince bir sabah kırağısı parlıyor. Yıllardır aradığın, kırık izini mağaralarda ve kil tabletlerde sürdüğün gerçek Mira artık yalnızca birkaç adım ötede canlı kanlı oturuyor."),
    "d6_s16_mira_ile": line(None, "Ellerinle yüzünü kapattıktan sonra derin bir soluk alan Mira'nın gözleri yıllardır ilk kez korkusuz bakıyor. Çatlak yanağındaki eski taş yara, soğuk kule taşlarının arasında ikinizin paylaştığı tek kader izi gibi duruyor."),
    "d6_s17_gecmisin_perdesi": line(None, "Çeşmenin yosun tutmuş soğuk kenarına otururken etraftaki bütün savaş sesleri bir anlığına uzaklaşıyor. Mira koynundan çıkardığı soluk bezin içinde Taş'a dair en eski sırrı saklamış; birleşen her kemik kıymığı bu taş döngünün kilidini zorlayabilir."),
    "d6_s18_parcalar": line(None, "Eski taş kapının derin oymaları elindeki kemik kanıtlarla titreşir gibi ince bir uğultu çıkarıyor. Dış avlu kapısından doğru hızla yaklaşan sert çizme sesleri duyulurken elindeki bütün parçaları ya da bilek gücünü kapıyı aşmaya yöneltmelisin."),
    "d6_s19_basrahip_baskini": line(None, "Ağır granit botların gümbürtülü sesi avlunun dört bir yanından yankılanıyor. Başrahip kör gözleriyle bile Mira ile senin yerini şaşmaz bir kesinlikle bulmuş; arkandaki büyük iç kapı taş dişlilerin sesiyle neredeyse kapanmak üzere."),
    "d6_s20_yoldas_son_sinav": line(None, "Kapı aralığı bir insanın ancak yan dönerek sığabileceği kadar küçülmüşken kemik uçlu oklar eşik taşlarına çarpıp kızıl kıvılcımlar saçıyor. Ya yıllardır kurduğun sarsılmaz güvene dayanacaksın ya da son gücünle bu dar aralıktan fırlayacaksın."),
    "d6_s21_kapi_muhurlenir": line(None, "Devasa taş kapının paslı eklemlerinden ağır bir gıcırtı yükselirken dışarıdaki mızrak uçları hâlâ karanlık boşluğu zorluyor. Son kilit mandalını yerine düşürmeden ne sen güvendesin ne de soluk soluğa kalan Mira'nın nefes alacak vakti var."),
    "d6_s22_gun6_sonu": line(None, "Taş sahanlıkta hiç esmeyen durgun havanın içinde ikinizin kesik solukları küçük ateşin çıtırtısıyla yarışıyor. Yarın kule merdivenlerinden zirveye çıktığınızda altı günlük bütün kanlı yolculuğun tek bir hükme bağlanacağını bilerek geceyi geçiriyorsunuz."),
    # Day 7 tamamlamaları (<40w temizliği + ortalama >= 84w)
    "d7_s02_kul_yankisi": line(None, "Kül Köyü'nün yanık ahşap ve toprak kokusu bir anda tazelenmiş gibi genzini yakıyor. Külden örülmüş donuk figürlerin arasından yürürken her adımda kendi vicdanının ya bir tüy kadar hafiflediğini ya da taş gibi göğsüne çöktüğünü hissediyorsun."),
    "d7_s03_batak_yankisi": line(None, "Sisli bataklığın soğuk çamuru botlarına yeniden doluyormuş hissi veriyor. Karanlığın içinden gelen Sevra'nın duası ve Vesk'in titrek sesi, beşinci günün taş kapılarında bıraktığın güven ya da ihanet izlerini bir bir önüne seriyor."),
    "d7_s04_sehir_yankisi": line(None, "Altın parıltısı gözlerini kamaştırırken Kervan Kavşağı'nın gürültülü sokakları gerçekçi bir sanrı gibi etrafını sarıyor. Terazi kefelerinin soğuk şakırtısı altında kime sadık kaldığın, ilerideki merdiven kilidinin nasıl açılacağını belirliyor."),
    "d7_s05_tas_muhafizi": line(None, "Sahanlığın dar granit taşları dev savaşçının ezici ağırlığı altında derinden inliyor. Kör ama sese duyarlı başı en küçük nefes kımıldayışını bile yakalarken yukarıya giden son merdivenin önündeki bu canlı duvarı aşmak zorundasın."),
    "d7_s06_basrahip_yolu": line(None, "Granit devin göğsündeki derin çatlaklardan kızıl bir köz ışığı sızıyor. Başrahip bu devasa kabuğun içinden konuşmaya devam ederken hangi zayıf noktasına yüklenip zırhını indireceğine şimdi karar veriyorsun."),
    "d7_s07_kilic_yolu": [
        line(None, "Demir kılıcının taş zırha her çarpışında dar sahanlık kıpkırmızı kıvılcımlarla aydınlanıyor; taş kabuğun çatlakları büyüdükçe içeriden küflü kemik, eski ter ve yanık kül kokusu sızıyor."),
        line(None, "Dev savaşçının savurduğu her granit yumruk sahanlığın zeminini parçalayarak üstüne yıkılıyor. Kolların acıdan uyuşmaya başlamışken son bir ölümcül hamleyle gövdesindeki çatlağı yarmalı ya da yıllardır bilediğin kılıç ustalığını konuşturmalısın."),
    ],
    "d7_s08_golge_yolu": [
        line(None, "Taş muhafızın omuzlarından ve dizlerinden duvarlara uzanan kalın kemik zincirleri bu devasa gövdeyi ayakta tutan asıl bağlar gibi gerilmiş. Karanlık sütun gölgelerinin arasından sessizce akıp o zincirlerin zayıf kilidine yaklaşmaya çalışıyorsun."),
        line(None, "Granit zırh körlemesine önünü tararken her adımda nefesini kesip taşın titreşimini dinlemek zorundasın. İster doğrudan zincirlere atıl ister elindeki keskin becerileri kullanarak devin tüm dayanağını bir nefeste kes."),
    ],
    "d7_s09_ad_yolu": [
        line(None, "Yüzyıllar önce Drakmor'a ilk adımını atan Birinci Yolcu'nun herkesin zihninden silinmiş o gerçek adı, kule rüzgârının içinde ince bir fısıltı gibi titreşiyor. Kendi kendini bu taşın sonsuz koruyucusu ilan eden adamın zırhı bile o sesten ürküyor."),
        line(None, "Unvanların, kemik zırhların ve taş maskelerin ardına saklanan gerçek ismi doğru biçimde haykırdığın an karşındaki kibirli irade kırılabilir; ama tereddüt edersen granit yumruk tek vuruşta seni ezecek."),
    ],
    "d7_s10_basrahip_son_nefes": line(None, "Parçalanan taş gövdeden yükselen ağır toz bulutu yavaşça zemine çökerken yaşlı ses kulenin yüksek kubbesine karışıp dağılıyor. Artık en tepedeki sunakla aranda yalnızca gökyüzüne açılan son taş merdiven kaldı."),
    "d7_s11_zirve_merdiveni": line(None, "Zirveye açılan soğuk gökyüzü merdiven boşluğunun ucundan beyaz bir ışık şeridi gibi içeri sızıyor. Mira duvardan destek alarak adım atmaya çalışsa da altı günün bütün yorgunluğu omuzlarından ağır ağır taşıyor."),
    "d7_s11b_merdiven_cokusu": line(None, "Kırılan basamakların taş parçaları derin kuyunun karanlığına dökülürken aşağıdaki soğuk boşluk rüzgârla yukarı çekiyor. Tutunacak tek nokta karşı sahanlığın ucu ve duvardaki eski taş halat halkası."),
    "d7_s12_hukum_salonu": line(None, "Kırık aynaların paslı çerçevelerinde yankılanan gökyüzü ışığı salonun siyah mermer zeminini gümüş şeritlere bölüyor. Havada dönen gri kürenin çıkardığı ağır, düzenli titreşim bütün kemiklerinin içine kadar işliyor."),
    "d7_s13_tas_konusur": line(None, "Kürenin otuz beş yüzündeki parıltı tek tek sönüp yeniden yanıyor; sanki geçmişte kırılmış bütün yolcular aynı anda ağzını açıp aynı soruyu soruyor. Ayaklarının altındaki taş giderek soğuyor, son karar anı yaklaşıyor."),
    "d7_s14_miranin_son_sozu": line(None, "Mira kırık ayna ışığının altında kendi yüzündeki eski çatlağa son kez dokunup elini indiriyor. Altı gündür süren arayış, kaçış ve kavuşma bu sade, duru sözlerin ardından sunaktaki karara bağlanacak."),
    "d7_s15_yoldasin_son_sozu": [
        line(None, "Sarmal merdivenden son olarak seninle birlikte zirveye çıkan gölge, dönen Hüküm Taşı'nın soğuk gümüş ışığı altında soluk soluğa duraklıyor. Yedi gün boyunca yan yana geçtiğiniz ölüm tuzaklarından, açlıktan ve ihanet sınavlarından sonra artık ikinizin arasında saklı tek bir söz bile kalmamış."),
        line(None, "Yoldaşın kılıcını veya yıpranmış çantasını hafifçe yere bırakıp başını kaldırıyor; vereceğin son karanlık ya da aydınlık kararın gölgesinde bile seninle aynı tarafta durmaya hazır olduğunu bakışlarıyla söylüyor."),
    ],
    "d7_s16_sunak_tepkisi": [
        line(None, "Siyah taş sunağın cilalı eşiğine yaklaştığın an cebindeki, çantandaki ve avucunun içindeki her kadim işaret aynı anda kıpırdanıyor. Soğuk taş gövde kendi kayıp parçalarını tanımış gibi uğulduyor; gökyüzünden süzülen rüzgâr bile salonun ortasında duruluyor."),
        line(None, "Kader Zarı avucunda parlak altın bir sıcaklık yayarken yolculuk boyunca topladığın bütün kemik ve anı izleri havada ağır ağır dönen kürenin hızını yavaşlatmaya başlıyor."),
    ],
    "d7_s17_son_karar": line(None, "Kırık aynaların içindeki bütün soluk yansımalar kıpırtısız kalmış, yalnızca sunağın önündeki senin nefesin duyuluyor. Vereceğin hüküm yalnızca kendi canını değil, Drakmor'un yarınını ve kardeşinin kaderini de sonsuza dek yazacak."),
    "d7_s18_kafes_sinavi": [
        line(None, "Bir araya getirdiğin üç kemik kıymığını ve Arşiv'den söktüğün İrfan rün bilgisini havada dönen kürenin tam kalbine doğrulttuğun an sunağın siyah granit tabanı derinden çatlamaya başlıyor."),
        line(None, "Yüzyıllardır Drakmor'u boğan görünmez Kafes ilk kez yerinden sarsılıyor; uzak ufku kapatan kurşuni sınır sisi parçalanmak üzere titrerken Kader Zarı en son ve en büyük sınavını başlatıyor."),
    ],
    "d7_s19_irade_sinavi": [
        line(None, "Kule Maskesi ile yolculuk boyunca biriktirdiğin merhamet kanıtları sunağın taş yüzeyinde tek bir aydınlık çizgide birleşiyor. Zarının hilelerine ya da sahte vaatlere değil, kendi çıplak iradene ve kurtardığın bütün hayatların ağırlığına güveniyorsun."),
        line(None, "Hüküm Taşı son bir kez bütün gücüyle seni tartmak için kör edici parıltısını artırıyor; ayakta kalabilirsen döngünün kilidi kırılacak ve Drakmor kendi sabahına uyanacak."),
    ],
    "d7_s19b_son_atis_yankisi": line(None, "Zirvenin dondurucu rüzgârı bir anlığına tamamen susuyor; Hüküm Taşı'nın önündeki taş sunakta verdiğin karar artık geri döndürülemez bir gerçeğe dönüşmek üzere. Gözlerini açtığında son yankının nereye ulaştığını göreceksin."),
}


def ensure_companion_depth_and_safety(day, data):
    s = {sc["id"]: sc for sc in data["scenes"]}

    # 1. Karakterlere özgü Day 5 ve Day 6 ek yoldaş seçenekleri
    if day == 5:
        append_choices(
            s["d5_s06_manastir_avlusu"],
            [
                make_choice(
                    "c06_darya_avlu",
                    "Darya'ya avludaki mürit nöbetçilerinin duruşunu sor.",
                    next_scene_id="d5_s06_manastir_avlusu",
                    stay_in_scene=True,
                    required_flags=["yoldas_darya"],
                    forbidden_flags=["darya_avlu_yorum"],
                    set_flags=["darya_avlu_yorum"],
                    response_dialogue=[
                        line("Darya", "Ön sıradakiler açlıktan titriyor; gerçekten dövüşenler yalnızca yan kapıdaki şu iki zırhlı. Gerekirse ilk onları düşürürüz."),
                        line(None, "Darya'nın soğukkanlı tespiti avludaki gerginliği bir parça hafifletiyor."),
                    ],
                ),
                make_choice(
                    "c06_pip_avlu",
                    "Pip'e avlunun gölge köşelerindeki gizli geçişleri gözlet.",
                    next_scene_id="d5_s06_manastir_avlusu",
                    stay_in_scene=True,
                    required_flags=["yoldas_pip"],
                    forbidden_flags=["pip_avlu_yorum"],
                    set_flags=["pip_avlu_yorum"],
                    response_dialogue=[
                        line("Pip", "Çeşmenin sağındaki revir kapısı sürgüsüz, sol yan koridor da karanlık. Yakalanırsak ikisinden birine fırlayabiliriz."),
                        line(None, "Pip parmak ucuyla duvar dibindeki gölgeleri işaret edip sırtını sütuna yaslıyor."),
                    ],
                ),
                make_choice(
                    "c06_marn_avlu",
                    "Marn'dan Tamsin'in söylediği eski tapınak düzenini doğrulamasını iste.",
                    next_scene_id="d5_s06_manastir_avlusu",
                    stay_in_scene=True,
                    required_flags=["yoldas_marn"],
                    forbidden_flags=["marn_avlu_yorum"],
                    set_flags=["marn_avlu_yorum"],
                    response_dialogue=[
                        line("Marn", "Kefe rahiplerinin yazıtları çeşmenin kaidesinde hâlâ duruyor! Arşiv merdiveni de mutlaka Sevra'nın beklediği o kanadın altında olmalı."),
                        line(None, "Marn çantasından çıkardığı kömür ucuyla hızla birkaç işaret karalıyor."),
                    ],
                ),
            ],
        )
        append_choices(
            s["d5_s12_arsiv_inis"],
            [
                make_choice(
                    "c13_darya_arsiv",
                    "Darya'ya merdiven başını kollamasını söyle.",
                    next_scene_id="d5_s12_arsiv_inis",
                    stay_in_scene=True,
                    required_flags=["yoldas_darya"],
                    forbidden_flags=["darya_arsiv_onlem"],
                    set_flags=["darya_arsiv_onlem"],
                    response_dialogue=[
                        line("Darya", "Yukarıdaki merdiven dar, tek bir kılıçla bile beş müriti tutarım. Sen şu kapağı açmaya odaklan."),
                        line(None, "Sırtını kollayan güçlü bir gölgenin güveniyle kilide yaklaşıyorsun."),
                    ],
                ),
                make_choice(
                    "c13_pip_arsiv",
                    "Pip'in taş kapağın kenarındaki gizli mandalları yoklamasını iste.",
                    next_scene_id="d5_s12_arsiv_inis",
                    stay_in_scene=True,
                    required_flags=["yoldas_pip"],
                    forbidden_flags=["pip_arsiv_onlem"],
                    set_flags=["pip_arsiv_onlem"],
                    response_dialogue=[
                        line("Pip", "Eski Kefe kilidi bu... Kenardaki paslı tel tuzak değil, denge pimiymiş. Yüklenirsen sağdan kırılır."),
                        line(None, "Pip'in işareti kapağın nasıl işlediğini gözünün önüne seriyor."),
                    ],
                ),
                make_choice(
                    "c13_marn_arsiv",
                    "Marn'a duvara kazınmış otuz altı sayılarının anlamını sor.",
                    next_scene_id="d5_s12_arsiv_inis",
                    stay_in_scene=True,
                    required_flags=["yoldas_marn"],
                    forbidden_flags=["marn_arsiv_onlem"],
                    set_flags=["marn_arsiv_onlem"],
                    response_dialogue=[
                        line("Marn", "Her otuz altı sayısı kendinden önceki bir döngüyü mühürlemek için kazınmış; sanki biri kaç kez denediklerini duvarlara çetele tutmuş."),
                        line(None, "Marn ürpererek parmaklarını buz gibi duvar taşından çekiyor."),
                    ],
                ),
            ],
        )
        append_choices(
            s["d5_s18_miranin_mesaji"],
            [
                make_choice(
                    "c19_darya_not",
                    "Darya'ya duvardaki taze kan izini göster.",
                    next_scene_id="d5_s18_miranin_mesaji",
                    stay_in_scene=True,
                    required_flags=["yoldas_darya"],
                    forbidden_flags=["darya_not_yorumu"],
                    set_flags=["darya_not_yorumu"],
                    response_dialogue=[
                        line("Darya", "Kan hâlâ nemli. Kardeşin yaralı da olsa köprüye ulaşmayı başarmış; şimdi yukarıyı yarıp ona yetişme sırası bizde."),
                        line(None, "Darya kılıcını kınından biraz çekip basamakların yukarısına bakıyor."),
                    ],
                ),
                make_choice(
                    "c19_pip_not",
                    "Pip'e Mira'nın tebeşirle çizdiği gizli yön okunu incelet.",
                    next_scene_id="d5_s18_miranin_mesaji",
                    stay_in_scene=True,
                    required_flags=["yoldas_pip"],
                    forbidden_flags=["pip_not_yorumu"],
                    set_flags=["pip_not_yorumu"],
                    response_dialogue=[
                        line("Pip", "Bu ok yalnızca çıkış yönü değil, sokak hırsızlarının kullandığı 'yukarıda nöbetçi var' işareti! Çok dikkatli çıkmalıyız."),
                        line(None, "Pip eşiğe doğru sokulup yukarıdaki koridordan gelen sesleri dinliyor."),
                    ],
                ),
                make_choice(
                    "c19_marn_not",
                    "Marn'la kömür el yazısındaki son cümlenin altını oku.",
                    next_scene_id="d5_s18_miranin_mesaji",
                    stay_in_scene=True,
                    required_flags=["yoldas_marn"],
                    forbidden_flags=["marn_not_yorumu"],
                    set_flags=["marn_not_yorumu"],
                    response_dialogue=[
                        line("Marn", "'Yedinci ve son şansımız'... Mira da döngünün sayısını biliyor; bunu kulede kendi gözleriyle çözmüş."),
                        line(None, "Marn defterini sıkıca kapatıp göğsüne bastırıyor."),
                    ],
                ),
            ],
        )
    elif day == 6:
        append_choices(
            s["d6_s11_barikat_sonrasi"],
            [
                make_choice(
                    "c11_darya_barikat",
                    "Darya'ya köprü gedikindeki yaralıların güvenliğini sor.",
                    next_scene_id="d6_s11_barikat_sonrasi",
                    stay_in_scene=True,
                    required_flags=["yoldas_darya"],
                    forbidden_flags=["darya_barikat_yorumu"],
                    set_flags=["darya_barikat_yorumu"],
                    response_dialogue=[
                        line("Darya", "Halk kendi kırık kalkanlarıyla bile geçidi tutuyor. Bu insanlar senin yürüdüğün yola güvendi; geriye dönemezler."),
                        line(None, "Darya omuz başından geriye bakıp kılıç kemerini sıkılaştırıyor."),
                    ],
                ),
                make_choice(
                    "c11_pip_barikat",
                    "Pip'in mürit barikatında kalan şifalı keseleri toplamasını izle.",
                    next_scene_id="d6_s11_barikat_sonrasi",
                    stay_in_scene=True,
                    required_flags=["yoldas_pip"],
                    forbidden_flags=["pip_barikat_yorumu"],
                    set_flags=["pip_barikat_yorumu"],
                    stat_changes={"health": 3},
                    response_dialogue=[
                        line("Pip", "Nöbetçinin kemerinden temiz bir sargı bezi aşırdım! Şu omzundaki kesiği hemen saralım da kule avlusunda kan izi bırakma."),
                        line(None, "Pip aceleyle kolundaki kesiği temiz bezle sıkıca bağlıyor."),
                    ],
                ),
                make_choice(
                    "c11_marn_barikat",
                    "Marn'ın avlu kapısındaki taş oymaları hakkında ne bildiğini sor.",
                    next_scene_id="d6_s11_barikat_sonrasi",
                    stay_in_scene=True,
                    required_flags=["yoldas_marn"],
                    forbidden_flags=["marn_barikat_yorumu"],
                    set_flags=["marn_barikat_yorumu"],
                    response_dialogue=[
                        line("Marn", "Kule kapısının hemen önünde nöbet tutan Taş Muhafızları yalnızca zarı değil, kalbinin sesini de dinler. Hazır yürüyelim."),
                        line(None, "Marn derin bir soluk alıp kapının karanlık kemerine doğru ilerliyor."),
                    ],
                ),
            ],
        )

    # 2. Genel 'yalniz_yolcu' yasaklı yeni seçeneklere 'yoldas_kaybedildi' ekle; c18_nobet eski halinde kalır
    for sc in data["scenes"]:
        for c in sc["choices"]:
            ff = c.get("forbidden_flags")
            if c["id"] == "c18_nobet":
                c["forbidden_flags"] = ["yalniz_yolcu"]
            elif ff and "yalniz_yolcu" in ff and "yoldas_kaybedildi" not in ff:
                ff.append("yoldas_kaybedildi")

    # 3. Diyalog kelime derinleştirme
    for sid, item in EXTRA_LINES.items():
        if sid not in s:
            continue
        sc = s[sid]
        if isinstance(item, list):
            # Tam değiştirme yalnız kısa tek satırlık D7 sahneleri için
            sc["dialogue"] = item
        else:
            existing_texts = {d["text"] for d in sc["dialogue"]}
            if item["text"] not in existing_texts:
                sc["dialogue"].append(item)

    # 4. Otomatik güvenlik doğrulamaları
    if day == 4:
        assert not any("yanında yürüyen" in l["text"] for l in s["d4_s18_yoldas_ikilemi"]["dialogue"])
    elif day == 5:
        assert s["d5_s22_sevranin_kapisi"].get("character_id") is None
        assert all(l.get("speaker") != "Rahibe Sevra" for l in s["d5_s22_sevranin_kapisi"]["dialogue"])
    elif day == 6:
        assert s["d6_s14a_ortak_yol"].get("character_id") is None
        assert not any("Darya" in l["text"] for l in s["d6_s14a_ortak_yol"]["dialogue"])
    elif day == 7:
        assert len(s["d7_s18_kafes_sinavi"]["choices"]) == 1

    forbidden_subs = [
        "üçü sende",
        "cebinde titriyor",
        "Mira kemik parçalarına bakıyor",
        "sıcak bir kemik d36",
        "kızardeşini",
        "mağaza ağzı",
        "Bu yaştaki et",
    ]
    for sc in data["scenes"]:
        w = sum(len(l["text"].split()) for l in sc["dialogue"])
        assert w >= 40, f"Day {day} {sc['id']} word count too low: {w}"
        full = " ".join(l["text"] for l in sc["dialogue"])
        for sub in forbidden_subs:
            assert sub not in full, f"Forbidden substring {sub!r} in {sc['id']}"
        for c in sc["choices"]:
            assert "olabilir ama" not in c["text"], f"Forbidden choice phrase in {sc['id']}/{c['id']}"


def main():
    handlers = {
        4: polish_day4,
        5: polish_day5,
        6: polish_day6,
        7: polish_day7,
    }
    for day, fn in handlers.items():
        path = os.path.join(DATA_DIR, f"day{day}.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        fn(data)
        ensure_companion_depth_and_safety(day, data)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"Updated {path}")


if __name__ == "__main__":
    main()
