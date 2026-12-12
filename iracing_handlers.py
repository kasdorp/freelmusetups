"""iRacing part of the bot: car type -> car -> track -> week -> maker -> file.

One callback walks the whole tree: "ir|<node id>" opens a screen, "irf|<setup
id>" sends a file. Screens with a single option are skipped (see skip_single)."""
from __future__ import annotations

from html import escape as html_escape

from aiogram import F, Router
from aiogram.types import CallbackQuery, FSInputFile, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

import iracing as ir
import storage
from handlers import is_subscribed, kb_subscribe, user_lang
from i18n import t
from keyboards import kb_file_donate, nav_row

router = Router()

_PROMPT = {"root": "ir_choose_cat", "cat": "ir_choose_car", "car": "ir_choose_track",
           "track": "ir_choose_when", "when": "ir_choose_author", "author": "ir_choose_file"}


def screen(node: ir.Node, lang: str) -> tuple[str, InlineKeyboardMarkup]:
    """Text and buttons of one step; the text repeats what is chosen so far."""
    lines = [t(lang, "ir_title")]
    chosen = [html_escape(ir.node_name(n, lang)) for n in reversed(ir.trail(node).values())]
    if chosen:
        lines.append("✅ " + " → ".join(chosen))
    prompt = _PROMPT[node.level]
    if any(s.kind.oval for s in node.setups):
        prompt = "ir_choose_file_oval"
    lines += ["", t(lang, prompt)]
    if any(s.extra and s.kind.session for s in node.setups):
        lines += ["", t(lang, "ir_extra_hint")]

    b = InlineKeyboardBuilder()
    if node.setups:
        for s in node.setups:
            b.row(InlineKeyboardButton(text=ir.setup_name(s, lang), callback_data=f"irf|{s.id}"))
    else:
        buttons = [
            InlineKeyboardButton(text=f"{ir.node_name(c, lang)}  ({c.count})", callback_data=f"ir|{c.id}")
            for c in node.children
        ]
        per_row = 2 if node.level == "car" else 1   # tracks are many and short
        for i in range(0, len(buttons), per_row):
            b.row(*buttons[i:i + per_row])
    back = ir.back_target(node)
    b.row(*nav_row(lang, f"ir|{back.id}" if back else None))
    return "\n".join(lines), b.as_markup()


async def open_node(cb: CallbackQuery, node_id: str) -> None:
    lang = user_lang(cb.from_user.id) or "en"
    lib = ir.get_library()
    if not lib.setups:
        await cb.answer(t(lang, "empty_library"), show_alert=True)
        return
    node = lib.nodes.get(node_id)
    if node is None:    # the library changed since this menu was sent
        text, kb = screen(lib.root, lang)
        text = t(lang, "menu_outdated") + "\n\n" + text
    else:
        text, kb = screen(ir.skip_single(node), lang)
    await cb.message.edit_text(text, reply_markup=kb)
    await cb.answer()


@router.callback_query(F.data.in_({"ir|root", "checksub|ir"}))
async def cb_root(cb: CallbackQuery) -> None:
    lang = user_lang(cb.from_user.id) or "en"
    if not await is_subscribed(cb.bot, cb.from_user.id):
        if cb.data == "checksub|ir":
            await cb.answer(t(lang, "sub_still_missing"), show_alert=True)
            return
        await cb.message.edit_text(t(lang, "subscribe_required"),
                                   reply_markup=kb_subscribe(lang, check_cb="checksub|ir"))
        await cb.answer()
        return
    await open_node(cb, "root")


@router.callback_query(F.data.startswith("ir|"))
async def cb_node(cb: CallbackQuery) -> None:
    await open_node(cb, cb.data.split("|", 1)[1])


@router.callback_query(F.data.startswith("irf|"))
async def cb_setup(cb: CallbackQuery) -> None:
    lang = user_lang(cb.from_user.id) or "en"
    found = ir.get_library().setups.get(cb.data.split("|", 1)[1])
    if found is None or not found[0].path.is_file():
        ir.get_library(force=True)
        return await open_node(cb, "outdated")
    setup, node = found
    await cb.answer("📥 ...")
    at = ir.trail(node)
    caption = t(
        lang, "ir_caption",
        car=html_escape(ir.car_name(at["car"].key)),
        track=html_escape(at["track"].key),
        when=html_escape(ir.when_name(at["when"].key, lang)),
        author=html_escape(node.key),
        kind=html_escape(ir.setup_name(setup, lang)),
        folder=html_escape(at["car"].key),
    ) + "\n\n" + t(lang, "backup_bot")
    await cb.message.answer_document(FSInputFile(setup.path), caption=caption,
                                     reply_markup=kb_file_donate(lang))
    storage.record_download(car=f"iRacing {ir.car_name(at['car'].key)}", track=at["track"].key, author=node.key)
