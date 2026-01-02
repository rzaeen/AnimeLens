import random
import requests
import logging
from bs4 import BeautifulSoup
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# ================= CONFIG =================
TOKEN = "PUT_YOUR_TELEGRAM_BOT_TOKEN_HERE"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

logging.basicConfig(level=logging.INFO)

# ================= GENRES =================
GENRES = {
    "action": ("⚔️ أكشن", 1),
    "comedy": ("😂 كوميدي", 4),
    "fantasy": ("🧙 فنتازيا", 10),
    "drama": ("😢 دراما", 8),
    "horror": ("👻 رعب", 14),
    "romance": ("💖 رومانسي", 22)
}

# ================= SCRAPING =================

def scrape_myanimelist(kind, genre_id):
    if kind == "tv":
        url = f"https://myanimelist.net/anime/genre/{genre_id}"
        label = "🎌 مسلسل أنمي"
    else:
        url = f"https://myanimelist.net/anime/genre/{genre_id}/Movie"
        label = "🎬 فيلم أنمي"

    r = requests.get(url, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    cards = soup.select(".js-anime-category-producer")
    if not cards:
        return None

    anime = random.choice(cards)

    title = anime.select_one("h2 a").text.strip()
    score = anime.select_one(".score")
    score = score.text.strip() if score else "N/A"
    img = anime.select_one("img")["data-src"]

    return {
        "type": label,
        "title": title,
        "score": score,
        "img": img
    }


def scrape_animeplanet(kind, genre_name):
    if kind == "tv":
        url = f"https://www.anime-planet.com/anime/all?include_tags={genre_name}"
        label = "🎌 مسلسل أنمي"
    else:
        url = f"https://www.anime-planet.com/anime/movies?include_tags={genre_name}"
        label = "🎬 فيلم أنمي"

    r = requests.get(url, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    cards = soup.select("li.card")
    if not cards:
        return None

    anime = random.choice(cards)
    title = anime.select_one("h3.cardName").text.strip()
    img = anime.select_one("img")["src"]

    return {
        "type": label,
        "title": title,
        "score": "غير متوفر",
        "img": img
    }


def get_anime(kind, genre_key):
    genre_name, genre_id = GENRES[genre_key]

    sources = ["mal", "animeplanet"]
    random.shuffle(sources)

    for src in sources:
        try:
            if src == "mal":
                return scrape_myanimelist(kind, genre_id)
            else:
                return scrape_animeplanet(kind, genre_key)
        except Exception:
            continue

    return None

# ================= UI =================

def main_menu():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📺 مسلسلات أنمي", callback_data="tv"),
            InlineKeyboardButton("🎬 أفلام أنمي", callback_data="movie")
        ]
    ])


def genre_menu(kind):
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⚔️ أكشن", callback_data=f"{kind}|action"),
            InlineKeyboardButton("🧙 فنتازيا", callback_data=f"{kind}|fantasy")
        ],
        [
            InlineKeyboardButton("😂 كوميدي", callback_data=f"{kind}|comedy"),
            InlineKeyboardButton("😢 دراما", callback_data=f"{kind}|drama")
        ],
        [
            InlineKeyboardButton("👻 رعب", callback_data=f"{kind}|horror"),
            InlineKeyboardButton("💖 رومانسي", callback_data=f"{kind}|romance")
        ],
        [
            InlineKeyboardButton("⬅️ رجوع", callback_data="back")
        ]
    ])

# ================= HANDLERS =================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎌 بوت توصيات الأنمي\n\nاختر النوع:",
        reply_markup=main_menu()
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "tv" or data == "movie":
        await query.message.reply_text(
            "اختر التصنيف 👇",
            reply_markup=genre_menu(data)
        )
        return

    if data == "back":
        await query.message.reply_text(
            "اختر النوع:",
            reply_markup=main_menu()
        )
        return

    kind, genre = data.split("|")
    result = get_anime(kind, genre)

    if not result or not result["img"]:
        await query.message.reply_text("❌ لم أستطع جلب أنمي، حاول مرة أخرى")
        return

    caption = (
        f"{result['type']}\n\n"
        f"🎬 الاسم: {result['title']}\n"
        f"⭐ التقييم: {result['score']}"
    )

    await query.message.reply_photo(
        photo=result["img"],
        caption=caption,
        reply_markup=genre_menu(kind)
    )

# ================= RUN =================

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    print("🤖 Anime Recommendation Bot Running...")
    app.run_polling()

if __name__ == "__main__":
    main()
