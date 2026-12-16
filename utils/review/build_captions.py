from schemas.notifications import ReviewSchema

TYPE_CONFIG = {
    "courier": {
        "title": "Отзыв о курьере",
        "icon": "🚗",
        "label": "Курьер",
    },
    "vendor": {
        "title": "Отзыв о заведении",
        "icon": "🍽",
        "label": "Заведение",
    },
}

LOW_RATING_THRESHOLD = 3


def render_stars(rating: int | None) -> str:
    if not rating:
        return "—"
    return "⭐" * rating + f" ({rating}/5)"


def format_money(amount: int | None) -> str:
    if amount is None:
        return "—"
    return f"{amount:,}".replace(",", " ") + " сум"


def format_tags(tags: list[str] | None) -> str:
    if not tags:
        return "—"
    return ", ".join(tags)


def format_comment(comment: str | None) -> str:
    if not comment:
        return "Без комментария"
    return comment.strip()


def format_date(dt) -> str:
    if not dt:
        return "—"
    return dt.strftime("%d.%m.%Y %H:%M")


def build_alert_block(rating: int | None) -> str:
    if not rating:
        return ""

    if rating < LOW_RATING_THRESHOLD:
        return "🚨 <b>НИЗКИЙ РЕЙТИНГ!</b>\n" "Требует внимания\n\n"

    return ""


def build_caption(payload: ReviewSchema) -> str:
    config = TYPE_CONFIG.get(
        payload.type,
        {
            "title": "📦 Отзыв",
            "icon": "📦",
            "label": payload.type,
        },
    )

    # Основные данные
    order = payload.orderId or "—"
    user_name = payload.userName or "—"

    date = format_date(payload.created_at)
    order_date = format_date(payload.orderCreatedAt)

    rating = render_stars(payload.rating)
    tags = format_tags(payload.tags)
    comment = format_comment(payload.comment)

    # Информация о заказе
    vendor = payload.vendor or "—"
    courier = payload.courierName or "—"
    total = format_money(payload.orderTotal)

    alert_block = build_alert_block(payload.rating)

    subject_block = (
        f"{config['icon']} <b>{config['label']}:</b>\n"
        f"⭐ <b>Оценка:</b> {rating}\n"
        f"🏷 <b>Теги:</b> {tags}"
    )

    order_info_block = (
        f"🏪 <b>Заведение:</b> {vendor}\n"
        f"🚗 <b>Курьер:</b> {courier}\n"
        f"💰 <b>Сумма заказа:</b> {total}\n"
        f"📅 <b>Дата заказа:</b> {order_date}"
    )

    return (
        f"{alert_block}"
        f"📩 <b>{config['title']}</b>\n\n"
        f"📦 <b>Заказ:</b> #{order}\n"
        f"👤 <b>Пользователь:</b> {user_name}\n"
        f"🕒 <b>Дата отзыва:</b> {date}\n\n"
        f"<b>━━━━━━━━━━━━━━━</b>\n"
        f"📋 <b>Информация о заказе</b>\n"
        f"{order_info_block}\n\n"
        f"<b>━━━━━━━━━━━━━━━</b>\n"
        f"{subject_block}\n"
        f"<b>━━━━━━━━━━━━━━━</b>\n"
        f"💬 <b>Комментарий:</b>\n{comment}"
    )
