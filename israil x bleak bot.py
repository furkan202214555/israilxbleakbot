import logging
import aiohttp
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# ==================== KONFİGÜRASYON ====================
TOKEN = "8542128582:AAGJhXM7jhk_d3z2fCazOWYhsZGYBmJv0Gw"
OWNER_ID = 8419862392
API_BASE = "https://arastir.sbs/api"

# Kanallar
KANALLAR = [
    {"username": "bleakchecker", "link": "https://t.me/bleakchecker"},
    {"username": "bleakyedek", "link": "https://t.me/bleakyedek"},
    {"username": "israiltek", "link": "https://t.me/israiltek"},
    {"username": "israilkrallik", "link": "https://t.me/israilkrallik"},
]

# Tüm sorgular (her biri için endpoint, tip ve VIP bilgisi)
SORGULAR = [
    {"name": "AD SOYAD SORGU", "endpoint": "adsoyad.php", "type": "adsoyad", "vip": False},
    {"name": "TC SORGU", "endpoint": "tc.php", "type": "tc", "vip": False},
    {"name": "AİLE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SÜLALE SORGU", "endpoint": "sulale.php", "type": "sulale", "vip": True},
    {"name": "TCPRO SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "VERGİ NO SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "YAŞ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "BURÇ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ASKERLİK SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "TANRI SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "NVİ BAŞVURU SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "NVİ RANDEVU SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ÖLÜM TARİHİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "İNSTAGRAM S1ZMA", "endpoint": None, "type": None, "vip": True},
    {"name": "WHATSAPP S1ZMA", "endpoint": None, "type": None, "vip": True},
    {"name": "YOUTUBE S1ZMA", "endpoint": None, "type": None, "vip": True},
    {"name": "TİKTOK S1ZMA", "endpoint": None, "type": None, "vip": True},
    {"name": "İNSTAGRAM BOT BASMA", "endpoint": None, "type": None, "vip": True},
    {"name": "TELEGRAM BOT BASMA", "endpoint": None, "type": None, "vip": True},
    {"name": "TİKTOK BOT BASMA", "endpoint": None, "type": None, "vip": True},
    {"name": "X BOT BASMA", "endpoint": None, "type": None, "vip": True},
    {"name": "AD İL İLÇE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AD DOĞUM TARİHİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SOYAD İL İLÇE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SOYAD DOĞUM TARİHİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "DOĞUM TARİHİ İL İLÇE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AİLE PRO SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "HAYAT SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ANNE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "BABA SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ÇOCUK SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "KARDEŞ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "KUZEN SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "KIZL1K SOY4DI SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "TCDEN-GSM SORGU", "endpoint": "tcgsm.php", "type": "tcgsm", "vip": True},
    {"name": "GSMTC SORGU", "endpoint": "gsmtc.php", "type": "gsmtc", "vip": True},
    {"name": "TELEFON İMEİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "OPERATOR SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "İLK HANE-SON HANE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SİGORTA SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "İŞYERİ SORGU", "endpoint": "isyeri.php", "type": "isyeri", "vip": True},
    {"name": "İŞYERİ YETKİLİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ŞİRKET SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ESNAF SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AHİRET SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AM RENGİ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AYAK NO SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AKP SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ADRES PRO SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "ADRES SORGU", "endpoint": "adres.php", "type": "adres", "vip": True},
    {"name": "ÜNİVERSİTE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "E-OKUL SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "DEVAMSIZLIK SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AÖL VESİKA SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "LGS YERLEŞTİRME SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "EĞİTİM HAYATI SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "TAPU SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SAĞLIK BELGE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "MUAYENE SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "AŞI SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "GEBELİK SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "EHLİYET VESİKA SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "DD0S ATMA", "endpoint": None, "type": None, "vip": True},
    {"name": "K1MLİK OLUŞTURUCU", "endpoint": None, "type": None, "vip": True},
    {"name": "K1MLİK ARŞİVİ", "endpoint": None, "type": None, "vip": True},
    {"name": "PLAKADAN TC SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "PLAKA BORÇ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "PLAKA EGZOZ SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "HGS SORGU", "endpoint": None, "type": None, "vip": True},
    {"name": "SMS B0mber", "endpoint": None, "type": None, "vip": True},
    {"name": "İP Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Proxy List", "endpoint": None, "type": None, "vip": True},
    {"name": "DNS Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "İban Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Bin Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "CC Checker", "endpoint": None, "type": None, "vip": True},
    {"name": "Discord Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Decoderler", "endpoint": None, "type": None, "vip": True},
    {"name": "Domain Sorgulama", "endpoint": None, "type": None, "vip": True},
    {"name": "Mail Check sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Port Checker", "endpoint": None, "type": None, "vip": True},
    {"name": "Name Checker", "endpoint": None, "type": None, "vip": True},
    {"name": "Mac Sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Header sorgu", "endpoint": None, "type": None, "vip": True},
    {"name": "Asn Sorgu", "endpoint": None, "type": None, "vip": True}
]

# Sayfa başına buton sayısı
BUTON_PER_PAGE = 10

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==================== YARDIMCI FONKSİYONLAR ====================
async def kanal_kontrol(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    """Kullanıcının tüm kanallara üye olup olmadığını kontrol eder."""
    user_id = update.effective_user.id
    for kanal in KANALLAR:
        try:
            member = await context.bot.get_chat_member(chat_id="@" + kanal["username"], user_id=user_id)
            if member.status in ["left", "kicked"]:
                return False
        except Exception as e:
            logger.warning(f"Kanal kontrolü başarısız: @{kanal['username']} - {e}")
            continue
    return True

async def api_get(endpoint: str, params: dict) -> dict | None:
    """API'ye GET isteği gönderir ve JSON yanıtı döndürür. Hata durumunda None döner."""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{API_BASE}/{endpoint}", params=params, timeout=30) as resp:
                if resp.status == 200:
                    return await resp.json()
                else:
                    logger.error(f"API HTTP hatası {resp.status}: {await resp.text()}")
                    return None
    except Exception as e:
        logger.error(f"API isteği başarısız: {e}")
        return None

def ana_menu_markup():
    """Ana menüye dönüş butonu için InlineKeyboardMarkup üretir."""
    keyboard = [[InlineKeyboardButton("🔍 Ana Menü", callback_data="ana_menu")]]
    return InlineKeyboardMarkup(keyboard)

def kanal_mesaji_markup():
    """Kanal listesi ve doğrula butonu için InlineKeyboardMarkup üretir."""
    butonlar = []
    for kanal in KANALLAR:
        butonlar.append([InlineKeyboardButton(kanal["username"], url=kanal["link"])])
    butonlar.append([InlineKeyboardButton("🔄 Üyeliğimi Doğrula", callback_data="dogrula")])
    return InlineKeyboardMarkup(butonlar)

# ==================== KOMUT HANDLERLARI ====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start komutu - karşılama ve kanal kontrolü."""
    if not update.message:
        return

    context.user_data.clear()

    if await kanal_kontrol(update, context):
        await ana_menu(update, context)
    else:
        mesaj = (
            "👋 BLEAK – İSRAİL Sorgu Botuna Hoş Geldiniz. \n\n"
            "🔎 Bu bot üzerinden hızlı ve ücretsiz sorgulama işlemleri gerçekleştirebilirsiniz.\n\n"
            "📌 Botu kullanabilmek için aşağıdaki butonlarda bulunan kanallara katılım sağlamanız gerekmektedir.\n\n"
            "⚡ Üyelik işlemini tamamladıktan sonra /start butonuna tıklayarak botu yeniden başlatın. "
            "Sorgu menüsü otomatik olarak aktif olacaktır."
        )
        reply_markup = kanal_mesaji_markup()
        await update.message.reply_text(mesaj, reply_markup=reply_markup)

async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """VIP bilgi mesajı."""
    if not update.message:
        return

    context.user_data.clear()

    mesaj = (
        "👑 **VİP SORGU PANELİMİZ AKTİFTİR** ♾\n"
        "🔗 bleakcheck.fun\n"
        "📩 **İLETİŞİM:** @bleakds\n\n"
        "⚡️ **BLEAK CHECK VIP LİSTESİ** ⚡️\n"
        "▪️ **HAFTALIK VIP:** 450 TL\n"
        "▪️ **AYLIK VIP:** 800 TL\n"
        "▪️ **SINIRSIZ VIP:** 2500 TL\n"
        "▪️ **BAYİLİK:** 4000 TL\n"
        "📩 **İLETİŞİM:** @bleakds\n\n"
        "🆘 **VIP PANELİMİZ AKTİFTİR** 🆘\n\n"
        "📩 **İLETİŞİM:** @bleakds\n\n"
        "⚡️ **BLEAK CHECK VIP LİSTESİ** ⚡️\n"
        "▪️ **HAFTALIK VIP:** 500 TL\n"
        "▪️ **AYLIK VIP:** 850 TL\n"
        "▪️ **SINIRSIZ VIP:** 1800 TL\n"
        "▪️ **BAYİLİK:** 4000 TL\n"
        "📩 **İLETİŞİM:** @bleakds\n\n"
        "🔐 **Güvence ve kanıt kanalımız:**\n"
        "https://t.me/bleakkanit"
    )
    await update.message.reply_text(mesaj, parse_mode="Markdown")

# ==================== ANA MENÜ ====================
async def ana_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ana menü: ücretsiz ve VIP sorgular için iki büyük buton."""
    keyboard = [
        [InlineKeyboardButton("🆓 Ücretsiz Sorgular", callback_data="menu_ucretsiz")],
        [InlineKeyboardButton("👑 VIP Sorgular", callback_data="menu_vip")],
        [InlineKeyboardButton("📞 Destek @bleaksn", url="https://t.me/bleaksn")],
        [InlineKeyboardButton("🔐 GÜVENCE KANALI", url="https://t.me/bleakkanit")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    mesaj = (
        "🤖 **BLEAK - İSRAİL Sorgu Botu**\n\n"
        "Botu kullanırken vpn açınız yoksa kullanamazsınız. Lütfen yapmak istediğiniz işlemi seçin:\n"
        "• Ücretsiz sorgular için **🆓 Ücretsiz Sorgular**\n"
        "• VIP sorgular için **👑 VIP Sorgular**\n"
        "• VIP satın almak için @bleaksn ile iletişime geçin."
    )
    if update.message:
        await update.message.reply_text(mesaj, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.callback_query.edit_message_text(mesaj, reply_markup=reply_markup, parse_mode="Markdown")

# ==================== SORGU LİSTELEME (ÜCRETSİZ/VİP FİLTRELİ) ====================
async def ucretsiz_sorgular(update: Update, context: ContextTypes.DEFAULT_TYPE, page: int = 0):
    ucretsiz_list = [s for s in SORGULAR if not s["vip"]]
    await sorgu_listesi_goster(update, context, ucretsiz_list, page, "ucretsiz")

async def vip_sorgular(update: Update, context: ContextTypes.DEFAULT_TYPE, page: int = 0):
    vip_list = [s for s in SORGULAR if s["vip"]]
    await sorgu_listesi_goster(update, context, vip_list, page, "vip")

async def sorgu_listesi_goster(update: Update, context: ContextTypes.DEFAULT_TYPE, sorgu_list: list, page: int, tip: str):
    total_pages = (len(sorgu_list) + BUTON_PER_PAGE - 1) // BUTON_PER_PAGE
    start_idx = page * BUTON_PER_PAGE
    end_idx = min(start_idx + BUTON_PER_PAGE, len(sorgu_list))
    current_sorgular = sorgu_list[start_idx:end_idx]

    butonlar = []
    for i, sorgu in enumerate(current_sorgular):
        index = SORGULAR.index(sorgu)
        butonlar.append([InlineKeyboardButton(sorgu["name"], callback_data=f"sorgu_{index}")])

    nav_buttons = []
    if page > 0:
        nav_buttons.append(InlineKeyboardButton("◀️ Önceki", callback_data=f"{tip}_sayfa_{page-1}"))
    if page < total_pages - 1:
        nav_buttons.append(InlineKeyboardButton("Sonraki ▶️", callback_data=f"{tip}_sayfa_{page+1}"))
    if nav_buttons:
        butonlar.append(nav_buttons)

    butonlar.append([InlineKeyboardButton("🔙 Ana Menü", callback_data="ana_menu")])

    reply_markup = InlineKeyboardMarkup(butonlar)

    baslik = "🆓 **Ücretsiz Sorgular**" if tip == "ucretsiz" else "👑 **VIP Sorgular**"
    mesaj = f"{baslik}\n\nLütfen bir sorgu seçin:"

    if update.message:
        await update.message.reply_text(mesaj, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.callback_query.edit_message_text(mesaj, reply_markup=reply_markup, parse_mode="Markdown")

# ==================== CALLBACK HANDLERLARI ====================
async def dogrula_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if await kanal_kontrol(update, context):
        pending = context.user_data.get("pending_query")
        if pending is not None:
            await query.edit_message_text(
                "✅ Üyelik Doğrulandı! Şimdi sorgunuzu menüden tekrar seçebilirsiniz.",
                reply_markup=ana_menu_markup()
            )
            context.user_data.pop("pending_query", None)
        else:
            await query.edit_message_text(
                "✅ Üyelik Doğrulandı! /start butonuna tıklayarak botu yeniden başlatın."
            )
    else:
        await query.edit_message_text(
            "❌ Hala bazı kanallara üye değilsiniz. Lütfen tüm kanallara katılın ve tekrar deneyin.",
            reply_markup=kanal_mesaji_markup()
        )

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "menu_ucretsiz":
        await ucretsiz_sorgular(update, context, page=0)
    elif data == "menu_vip":
        await vip_sorgular(update, context, page=0)
    elif data == "ana_menu":
        await ana_menu(update, context)
    elif data.startswith("ucretsiz_sayfa_"):
        page = int(data.split("_")[2])
        await ucretsiz_sorgular(update, context, page=page)
    elif data.startswith("vip_sayfa_"):
        page = int(data.split("_")[2])
        await vip_sorgular(update, context, page=page)
    elif data.startswith("sorgu_"):
        await sorgu_callback(update, context)

async def sorgu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not await kanal_kontrol(update, context):
        index = int(query.data.split("_")[1])
        context.user_data["pending_query"] = index
        mesaj = (
            "🔒 Bu sorguyu kullanabilmek için önce aşağıdaki kanallara katılmalısınız.\n\n"
            "Kanallara katıldıktan sonra '🔄 Üyeliğimi Doğrula' butonuna tıklayın."
        )
        reply_markup = kanal_mesaji_markup()
        await query.edit_message_text(mesaj, reply_markup=reply_markup)
        return

    index = int(query.data.split("_")[1])
    sorgu = SORGULAR[index]

    if sorgu["vip"] and not sorgu.get("endpoint"):
        await query.edit_message_text(
            f"❌ **{sorgu['name']}** VIP üyelik gerektirir \n\n"
            "VIP üyelik hakkında bilgi almak için /vip komutunu kullanın veya @bleaksn ile iletişime geçin.",
            parse_mode="Markdown"
        )
        return

    if sorgu["endpoint"]:
        context.user_data["beklenen_sorgu"] = sorgu["name"]
        context.user_data["sorgu_endpoint"] = sorgu["endpoint"]
        context.user_data["sorgu_tipi"] = sorgu.get("type", sorgu["name"])

        if sorgu["type"] == "adsoyad":
            await query.edit_message_text(
                f"🔍 **{sorgu['name']}** seçildi.\n\n"
                "Lütfen **adı** girin:",
                parse_mode="Markdown"
            )
            context.user_data["adsoyad_adi"] = None
            context.user_data["adsoyad_soyadi"] = None
        elif sorgu["type"] in ["tc", "tcgsm", "isyeri", "adres", "sulale"]:
            await query.edit_message_text(
                f"🔍 **{sorgu['name']}** seçildi.\n\n"
                "Lütfen **TC kimlik numarasını** girin (11 haneli):",
                parse_mode="Markdown"
            )
        elif sorgu["type"] == "gsmtc":
            await query.edit_message_text(
                f"🔍 **{sorgu['name']}** seçildi.\n\n"
                "Lütfen **GSM numarasını** girin (10 haneli, başında 0 olmadan):",
                parse_mode="Markdown"
            )
        else:
            await query.edit_message_text(
                f"🔍 **{sorgu['name']}** seçildi.\n\n"
                "Lütfen gerekli bilgiyi girin:",
                parse_mode="Markdown"
            )
    else:
        await query.edit_message_text(
            f"❌ **{sorgu['name']}** için API bağlantısı henüz eklenmemiştir.",
            parse_mode="Markdown"
        )

# ==================== AD SOYAD İÇİN ÖZEL CALLBACK'LER ====================
async def adsoyad_direkt_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    adi = context.user_data.get("adsoyad_adi")
    soyadi = context.user_data.get("adsoyad_soyadi")
    if not adi or not soyadi:
        await query.edit_message_text("Hata: Ad veya soyad bilgisi eksik.")
        return

    await query.edit_message_text("🔍 Sorgulanıyor, lütfen bekleyin...")
    params = {"adi": adi, "soyadi": soyadi}
    sonuc = await api_get("adsoyad.php", params)

    if sonuc and sonuc.get("success") == "true":
        kayitlar = sonuc.get("data", [])
        if len(kayitlar) > 5:
            cevap = f"✅ {len(kayitlar)} kayıt bulundu. İlk 5:\n\n"
            kayitlar = kayitlar[:5]
        else:
            cevap = f"✅ {len(kayitlar)} kayıt bulundu:\n\n"

        for i, k in enumerate(kayitlar, 1):
            cevap += (
                f"{i}. {k.get('ADI', '-')} {k.get('SOYADI', '-')}\n"
                f"   TC: {k.get('TC', '-')}\n"
                f"   Doğum: {k.get('DOGUMTARIHI', '-')}\n"
                f"   Nüfus: {k.get('NUFUSIL', '-')} / {k.get('NUFUSILCE', '-')}\n"
                f"   Anne: {k.get('ANNEADI', '-')} (TC: {k.get('ANNETC', '-')})\n"
                f"   Baba: {k.get('BABAADI', '-')} (TC: {k.get('BABATC', '-')})\n"
                f"   Uyruk: {k.get('UYRUK', '-')}\n\n"
            )
        cevap += "\nDeveloper by @bleaksn"
        await query.edit_message_text(cevap, parse_mode="HTML", reply_markup=ana_menu_markup())
    else:
        hata_mesaji = "Bilinmeyen hata"
        if sonuc and "message" in sonuc:
            hata_mesaji = sonuc["message"]
        elif sonuc is None:
            hata_mesaji = "API sunucusuna ulaşılamadı veya zaman aşımı oluştu."
        await query.edit_message_text(f"❌ Sorgu başarısız: {hata_mesaji}", reply_markup=ana_menu_markup())

    context.user_data.clear()

async def adsoyad_il_ekle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await adsoyad_direkt_callback(update, context)

# ==================== MESAJ HANDLERI (KULLANICI GİRDİLERİ) ====================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.strip()
    beklenen = context.user_data.get("beklenen_sorgu")
    endpoint = context.user_data.get("sorgu_endpoint")
    sorgu_tipi = context.user_data.get("sorgu_tipi")

    if not beklenen or not endpoint:
        await update.message.reply_text(
            "❓ Herhangi bir sorgu seçmediniz.\n"
            "Lütfen önce menüden bir sorgu seçin veya /start ile menüyü açın."
        )
        return

    if sorgu_tipi == "adsoyad":
        if context.user_data.get("adsoyad_adi") is None:
            context.user_data["adsoyad_adi"] = text
            await update.message.reply_text("Şimdi **soyadı** girin:", parse_mode="Markdown")
            return
        elif context.user_data.get("adsoyad_soyadi") is None:
            context.user_data["adsoyad_soyadi"] = text
            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Direkt Sorgula", callback_data="adsoyad_direkt")],
                [InlineKeyboardButton("🗺 İl Ekle", callback_data="adsoyad_il_ekle")]
            ])
            await update.message.reply_text(
                "Filtreleme yapmak ister misiniz?",
                reply_markup=keyboard
            )
            return

    if sorgu_tipi in ["tc", "tcgsm", "isyeri", "adres", "sulale"]:
        if not text.isdigit() or len(text) != 11:
            await update.message.reply_text("❌ Geçersiz TC numarası. Lütfen **11 haneli** bir sayı girin.")
            return
        params = {"tc": text}
    elif sorgu_tipi == "gsmtc":
        if not text.isdigit() or len(text) != 10:
            await update.message.reply_text("❌ Geçersiz GSM numarası. Lütfen **10 haneli** (başında 0 olmadan) girin.")
            return
        params = {"gsm": text}
    else:
        params = {}

    await update.message.reply_text("🔍 Sorgulanıyor, lütfen bekleyin...")

    sonuc = await api_get(endpoint, params)

    if sonuc and sonuc.get("success") == "true":
        cevap = api_yanit_formatla(sonuc, sorgu_tipi)
        cevap += "\n\nDeveloper by @bleaksn"
        await update.message.reply_text(cevap, parse_mode="HTML", reply_markup=ana_menu_markup())
    else:
        hata_mesaji = "Bilinmeyen hata"
        if sonuc and "message" in sonuc:
            hata_mesaji = sonuc["message"]
        elif sonuc is None:
            hata_mesaji = "API sunucusuna ulaşılamadı veya zaman aşımı oluştu."
        await update.message.reply_text(f"❌ Sorgu başarısız: {hata_mesaji}", reply_markup=ana_menu_markup())

    context.user_data.clear()

def api_yanit_formatla(data: dict, tip: str) -> str:
    """API yanıtını okunabilir formata dönüştürür."""
    if tip == "tc":
        return (
            f"✅ **Kişi Bilgileri**\n\n"
            f"👤 Ad Soyad: {data.get('ADI', '-')} {data.get('SOYADI', '-')}\n"
            f"🆔 TC: {data.get('TC', '-')}\n"
            f"🎂 Doğum Tarihi: {data.get('DOGUMTARIHI', '-')}\n"
            f"📍 Nüfus: {data.get('NUFUSIL', '-')} / {data.get('NUFUSILCE', '-')}\n"
            f"👩 Anne Adı: {data.get('ANNEADI', '-')} (TC: {data.get('ANNETC', '-')})\n"
            f"👨 Baba Adı: {data.get('BABAADI', '-')} (TC: {data.get('BABATC', '-')})"
        )
    elif tip == "adres":
        return (
            f"✅ **Adres Bilgileri**\n\n"
            f"👤 Ad Soyad: {data.get('ADI', '-')} {data.get('SOYADI', '-')}\n"
            f"🆔 TC: {data.get('TC', '-')}\n"
            f"📍 Adres: {data.get('ADRES', '-')}\n"
            f"🏙 İl/İlçe: {data.get('IL', '-')} / {data.get('ILCE', '-')}"
        )
    elif tip == "tcgsm":
        gsm_list = data.get('GSM', [])
        if isinstance(gsm_list, list):
            gsm_str = "\n".join([f"📱 {g}" for g in gsm_list])
        else:
            gsm_str = f"📱 {gsm_list}"
        return (
            f"✅ **TC'ye Kayıtlı GSM Numaraları**\n\n"
            f"👤 Ad Soyad: {data.get('ADI', '-')} {data.get('SOYADI', '-')}\n"
            f"🆔 TC: {data.get('TC', '-')}\n"
            f"{gsm_str}"
        )
    elif tip == "gsmtc":
        return (
            f"✅ **GSM'den TC Sorgu**\n\n"
            f"📱 GSM: {data.get('GSM', '-')}\n"
            f"👤 Ad Soyad: {data.get('ADI', '-')} {data.get('SOYADI', '-')}\n"
            f"🆔 TC: {data.get('TC', '-')}"
        )
    elif tip == "isyeri":
        return (
            f"✅ **İşyeri Bilgileri**\n\n"
            f"👤 Ad Soyad: {data.get('ADI', '-')} {data.get('SOYADI', '-')}\n"
            f"🆔 TC: {data.get('TC', '-')}\n"
            f"🏢 İşyeri: {data.get('ISYERI', '-')}\n"
            f"📍 Adres: {data.get('ADRES', '-')}"
        )
    elif tip == "sulale":
        return f"✅ **Sülale Ağacı**\n\n```\n{json.dumps(data, indent=2, ensure_ascii=False)}\n```"
    else:
        return f"✅ **Sonuç**\n\n```\n{json.dumps(data, indent=2, ensure_ascii=False)}\n```"

# ==================== ANA FONKSİYON ====================
def main():
    app = (
        Application.builder()
        .token(TOKEN)
        .concurrent_updates(True)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("vip", vip))
    app.add_handler(CallbackQueryHandler(dogrula_callback, pattern="^dogrula$"))
    app.add_handler(CallbackQueryHandler(menu_callback, pattern="^(menu_|ana_menu|ucretsiz_sayfa_|vip_sayfa_|sorgu_)"))
    app.add_handler(CallbackQueryHandler(adsoyad_direkt_callback, pattern="^adsoyad_direkt$"))
    app.add_handler(CallbackQueryHandler(adsoyad_il_ekle_callback, pattern="^adsoyad_il_ekle$"))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot başlatılıyor...")
    app.run_polling()

if __name__ == "__main__":
    main()