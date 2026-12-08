#!/usr/bin/env python3
"""Build one-page A4 vocab cards, test, and answer key from words.json.

Example:
  python3 make_printables.py /workspace/vocab/unit15/words.json --prefix unit15
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DPI = 200
PAGE_W = round(210 / 25.4 * DPI)  # 1654
PAGE_H = round(297 / 25.4 * DPI)  # 2339

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google/Gothic A1")
FONTS = {
    "regular": FONT_DIR / "GothicA1-Regular.ttf",
    "medium": FONT_DIR / "GothicA1-Medium.ttf",
    "semibold": FONT_DIR / "GothicA1-SemiBold.ttf",
    "bold": FONT_DIR / "GothicA1-Bold.ttf",
    "extrabold": FONT_DIR / "GothicA1-ExtraBold.ttf",
}

NAVY = (30, 58, 95)
GOLD = (201, 148, 56)
GOLD_SOFT = (232, 200, 130)
PAPER = (255, 254, 251)
ROW_A = (255, 255, 255)
ROW_B = (241, 245, 250)
CARD_BORDER = (196, 206, 220)
INK = (26, 35, 50)
INK_SOFT = (70, 82, 98)
MUTED = (120, 130, 145)
LINE = (90, 100, 115)
WHITE = (255, 255, 255)
ANSWER = (20, 90, 70)


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS[weight]), size)


def text_w(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> int:
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0]


def fit_font(draw, text, weight, max_size, min_size, max_width):
    for size in range(max_size, min_size - 1, -1):
        fnt = font(weight, size)
        if text_w(draw, text, fnt) <= max_width:
            return fnt
    return font(weight, min_size)


def wrap_text(draw, text: str, fnt, max_width: int, max_lines: int = 2) -> list[str]:
    if text_w(draw, text, fnt) <= max_width:
        return [text]
    seps = ["; ", ", ", "·", " / ", "/", " "]
    for sep in seps:
        if sep in text:
            parts = text.split(sep)
            lines: list[str] = [parts[0]]
            for part in parts[1:]:
                if sep in {"; ", ", "}:
                    cand = lines[-1] + sep + part
                else:
                    cand = lines[-1] + sep + part
                if text_w(draw, cand, fnt) <= max_width:
                    lines[-1] = cand
                else:
                    lines.append(part)
            if len(lines) <= max_lines and all(
                text_w(draw, ln, fnt) <= max_width for ln in lines
            ):
                return lines
    lines, cur = [], ""
    for ch in text:
        cand = cur + ch
        if text_w(draw, cand, fnt) <= max_width or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines[:max_lines]


def fit_wrapped(draw, text, weight, max_size, min_size, max_width, max_lines=2):
    for size in range(max_size, min_size - 1, -1):
        fnt = font(weight, size)
        lines = wrap_text(draw, text, fnt, max_width, max_lines)
        if all(text_w(draw, ln, fnt) <= max_width for ln in lines) and len(lines) <= max_lines:
            if sum(len(x) for x in lines) >= len(text) - 4:
                return fnt, lines
    fnt = font(weight, min_size)
    return fnt, wrap_text(draw, text, fnt, max_width, max_lines)


def new_page() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    im = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    return im, ImageDraw.Draw(im)


def save_pdf(images: list[Image.Image], path: Path, title: str) -> None:
    rgb = [im.convert("RGB") for im in images]
    rgb[0].save(
        path,
        "PDF",
        resolution=float(DPI),
        save_all=True,
        append_images=rgb[1:] if len(rgb) > 1 else [],
        title=title,
    )


def infer_labels(data: dict, kicker: str | None, title: str | None) -> tuple[str, str]:
    raw_title = title or (data.get("title") or "").strip() or "영어 단어"
    if kicker:
        kick = kicker
    elif data.get("day") is not None:
        kick = f"DAY {data['day']}"
    elif data.get("unit") is not None:
        kick = f"UNIT {data['unit']}"
    else:
        kick = "VOCAB"
    # If the title is just "Unit 15" / "DAY 34", use it as the big title and keep kicker
    display_title = raw_title
    if data.get("day") is not None and raw_title and not raw_title.upper().startswith("DAY"):
        display_title = raw_title
    return kick, display_title


def compact_header(draw: ImageDraw.ImageDraw, kicker: str, title: str, subtitle: str, header_h: int = 126) -> int:
    draw.rectangle([0, 0, PAGE_W, header_h], fill=NAVY)
    draw.rectangle([0, header_h, PAGE_W, header_h + 7], fill=GOLD)
    draw.text((60, 32), kicker, font=font("semibold", 24), fill=GOLD_SOFT, anchor="lm")
    tfont = fit_font(draw, title, "extrabold", 46, 32, PAGE_W - 280)
    draw.text((60, 84), title, font=tfont, fill=WHITE, anchor="lm")
    draw.text(
        (PAGE_W - 60, 84),
        subtitle,
        font=font("medium", 26),
        fill=(220, 228, 238),
        anchor="rm",
    )
    return header_h + 7


def compact_footer(draw: ImageDraw.ImageDraw, text: str) -> None:
    draw.line([(60, PAGE_H - 58), (PAGE_W - 60, PAGE_H - 58)], fill=CARD_BORDER, width=2)
    draw.text((PAGE_W // 2, PAGE_H - 34), text, font=font("regular", 18), fill=MUTED, anchor="mm")


def load_icon(icons_dir: Path, english: str, size: int) -> Image.Image:
    path = icons_dir / f"{english.replace(' ', '_')}.png"
    im = Image.open(path).convert("RGBA")
    if im.size != (size, size):
        im = im.resize((size, size), Image.Resampling.LANCZOS)
    return im


def paste_icon(page: Image.Image, icons_dir: Path, english: str, cx: int, cy: int, size: int) -> None:
    im = load_icon(icons_dir, english, size)
    page.paste(im, (int(cx - size / 2), int(cy - size / 2)), im)


def make_cards(words: list[dict], icons_dir: Path, kicker: str, title: str, footer: str) -> Image.Image:
    page, draw = new_page()
    header_bottom = compact_header(draw, kicker, title, "암기 단어장")
    compact_footer(draw, footer)

    n = len(words)
    cols = 2
    rows = math.ceil(n / cols)
    margin_x = 44
    top = header_bottom + 14
    bottom = PAGE_H - 68
    gap_x, gap_y = 10, 6
    card_w = (PAGE_W - margin_x * 2 - gap_x) // cols
    card_h = (bottom - top - gap_y * (rows - 1)) // rows
    icon_size = min(70, card_h - 22)
    pad = 8
    num_d = 38

    for i, word in enumerate(words):
        col, row = divmod(i, rows)
        if i >= rows * (cols - 1) + (n - rows * (cols - 1)) and col == cols - 1:
            pass
        x0 = margin_x + col * (card_w + gap_x)
        y0 = top + row * (card_h + gap_y)
        bg = ROW_B if row % 2 == 0 else ROW_A
        draw.rounded_rectangle(
            [x0, y0, x0 + card_w, y0 + card_h],
            radius=12,
            fill=bg,
            outline=CARD_BORDER,
            width=2,
        )
        cy = y0 + card_h // 2
        nx = x0 + pad + num_d // 2 + 2
        draw.ellipse(
            [nx - num_d // 2, cy - num_d // 2, nx + num_d // 2, cy + num_d // 2],
            fill=NAVY,
        )
        nfont = font("bold", 15 if i + 1 >= 10 else 17)
        draw.text((nx, cy + 1), str(i + 1), font=nfont, fill=WHITE, anchor="mm")

        ix = x0 + pad + num_d + 10 + icon_size // 2
        paste_icon(page, icons_dir, word["english"], ix, cy, icon_size)

        tx = ix + icon_size // 2 + 12
        tw = x0 + card_w - pad - 8 - tx
        en = word["english"]
        ko = word.get("card_korean") or word["korean"]
        f_en = fit_font(draw, en, "extrabold", 32, 26, tw)
        f_ko, ko_lines = fit_wrapped(draw, ko, "medium", 28, 26, tw, max_lines=2)
        gap = 5
        en_h = 32
        ko_h = 30 if len(ko_lines) == 1 else 28
        block_h = en_h + gap + ko_h * len(ko_lines)
        ty = cy - block_h // 2
        draw.text((tx, ty + en_h // 2), en, font=f_en, fill=INK, anchor="lm")
        ky = ty + en_h + gap
        for li, line in enumerate(ko_lines):
            draw.text((tx, ky + li * ko_h + ko_h // 2), line, font=f_ko, fill=INK_SOFT, anchor="lm")

    return page


def make_test(
    shuffled: list[dict],
    kicker: str,
    title: str,
    footer: str,
    answers: bool,
) -> Image.Image:
    """Paper test / answer key. RULE (asher, 2026-12-07): NO images or icons here.
    Icons belong only on the memorization card sheet (make_cards)."""
    page, draw = new_page()
    n = len(shuffled)
    subtitle = "답안지" if answers else "영어 단어 시험"
    header_bottom = compact_header(draw, kicker, title, subtitle)
    compact_footer(draw, footer)

    margin_x = 48
    y = header_bottom + 16

    f_label = font("medium", 22)
    x = margin_x
    draw.text((x, y), "이름", font=f_label, fill=INK, anchor="lm")
    x += text_w(draw, "이름", f_label) + 12
    line_y = y + 14
    draw.line([(x, line_y), (x + 250, line_y)], fill=LINE, width=2)
    x += 250 + 28
    draw.text((x, y), "날짜", font=f_label, fill=INK, anchor="lm")
    x += text_w(draw, "날짜", f_label) + 12
    draw.line([(x, line_y), (x + 230, line_y)], fill=LINE, width=2)

    box_w, box_h = 210, 50
    bx = PAGE_W - margin_x - box_w
    by = y - 24
    draw.rounded_rectangle(
        [bx, by, bx + box_w, by + box_h],
        radius=9,
        outline=NAVY,
        width=3,
        fill=(247, 249, 252),
    )
    draw.text((bx + 12, by + box_h // 2), "점수", font=f_label, fill=NAVY, anchor="lm")
    slash = font("bold", 22)
    right = bx + box_w - 12
    total_label = f"/ {n}"
    draw.text((right, by + box_h // 2), total_label, font=slash, fill=NAVY, anchor="rm")
    slash_w = text_w(draw, total_label, slash)
    ul_x1 = right - slash_w - 8
    ul_x0 = ul_x1 - 62
    draw.line([(ul_x0, by + box_h // 2 + 12), (ul_x1, by + box_h // 2 + 12)], fill=NAVY, width=2)

    y += 40
    inst = "시험지와 같은 순서입니다. 정답을 확인하세요." if answers else "한글 뜻을 보고 영어 단어를 쓰세요."
    draw.text((margin_x, y), inst, font=font("medium", 20), fill=INK_SOFT, anchor="lm")
    y += 28
    draw.line([(margin_x, y), (PAGE_W - margin_x, y)], fill=GOLD, width=3)
    y += 12

    bottom = PAGE_H - 68
    cols = 2
    rows = math.ceil(n / cols)
    gap_x, gap_y = 16, 4
    col_w = (PAGE_W - margin_x * 2 - gap_x) // cols
    row_h = (bottom - y - gap_y * (rows - 1)) // rows

    mid = margin_x + col_w + gap_x // 2
    draw.line([(mid, y + 2), (mid, bottom - 2)], fill=CARD_BORDER, width=2)

    f_num = font("bold", 20)
    f_ans = font("extrabold", 26)

    for i, word in enumerate(shuffled):
        col, row = divmod(i, rows)
        x0 = margin_x + col * (col_w + gap_x)
        y0 = y + row * (row_h + gap_y)
        if row % 2 == 0:
            draw.rounded_rectangle(
                [x0, y0, x0 + col_w, y0 + row_h],
                radius=8,
                fill=(245, 248, 251),
                outline=None,
            )

        meaning_y = y0 + int(row_h * 0.32)
        line_y2 = y0 + int(row_h * 0.80)
        draw.text((x0 + 6, meaning_y), f"{i + 1}.", font=f_num, fill=NAVY, anchor="lm")
        ko_x = x0 + 44
        ko_max = col_w - 52
        ko = word.get("test_korean") or word["korean"]
        f_k, ko_lines = fit_wrapped(draw, ko, "medium", 28, 26, ko_max, max_lines=2)
        if len(ko_lines) == 1:
            draw.text((ko_x, meaning_y), ko_lines[0], font=f_k, fill=INK, anchor="lm")
        else:
            lh = 20
            start = meaning_y - lh // 2
            for li, line in enumerate(ko_lines):
                draw.text((ko_x, start + li * lh), line, font=f_k, fill=INK, anchor="lm")

        lx0, lx1 = x0 + 44, x0 + col_w - 6
        if answers:
            draw.line([(lx0, line_y2), (lx1, line_y2)], fill=(200, 214, 206), width=2)
            draw.text((lx0 + 2, line_y2 - 6), word["english"], font=f_ans, fill=ANSWER, anchor="ls")
        else:
            draw.line([(lx0, line_y2), (lx1, line_y2)], fill=LINE, width=2)

    return page


def load_pack(data: dict) -> tuple[list[dict], list[dict]]:
    words = []
    for row in data.get("words") or []:
        words.append(
            {
                "english": row["english"],
                "korean": row.get("korean") or "",
                "card_korean": row.get("card_korean") or row.get("korean") or "",
                "pos": row.get("part-of-speech") or row.get("pos") or "",
            }
        )
    if data.get("test_order"):
        shuffled = []
        for row in data["test_order"]:
            shuffled.append(
                {
                    "english": row["english"],
                    "korean": row.get("korean") or "",
                    "test_korean": row.get("test_korean") or row.get("korean") or "",
                    "pos": row.get("pos") or row.get("part-of-speech") or "",
                }
            )
    else:
        shuffled = [
            {**w, "test_korean": w.get("test_korean") or w["korean"]} for w in words
        ]
    return words, shuffled


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Build 1-page A4 cards, test, and answer key.")
    p.add_argument("words_json", type=Path)
    p.add_argument("--prefix", help="Output filename prefix (default: inferred)")
    p.add_argument("--icons", type=Path, default=None)
    p.add_argument("--kicker", default=None)
    p.add_argument("--title", default=None)
    p.add_argument("--outdir", type=Path, default=None)
    args = p.parse_args(argv)

    src = args.words_json
    if not src.is_file():
        print(f"Not found: {src}", file=sys.stderr)
        return 1
    data = json.loads(src.read_text(encoding="utf-8"))
    outdir = args.outdir or src.parent
    outdir.mkdir(parents=True, exist_ok=True)
    icons_dir = args.icons or (src.parent / "icons")
    if not icons_dir.is_dir():
        print(f"Icons folder not found: {icons_dir}", file=sys.stderr)
        return 1

    words, shuffled = load_pack(data)
    missing = [
        w["english"]
        for w in words
        if not (icons_dir / f"{w['english'].replace(' ', '_')}.png").exists()
    ]
    if missing:
        print(f"Missing icon PNGs: {missing}", file=sys.stderr)
        return 1

    kicker, title = infer_labels(data, args.kicker, args.title)
    prefix = args.prefix
    if not prefix:
        if data.get("unit") is not None:
            prefix = f"unit{data['unit']}"
        elif data.get("day") is not None:
            prefix = f"day{data['day']}"
        else:
            prefix = "vocab"

    n = len(words)
    book = data.get("book_range")
    book_txt = ""
    if isinstance(book, (list, tuple)) and len(book) == 2:
        book_txt = f"   ·   {book[0]}–{book[1]}"
    elif isinstance(book, str):
        book_txt = f"   ·   {book}"

    card_footer = f"{title}{book_txt}   ·   {n}단어 한 장   ·   아이콘: Twemoji (CC-BY 4.0)"
    test_kind = "시험"
    test_footer = f"{title}{book_txt}   ·   {test_kind} 한 장   ·   {n}문항"
    ans_footer = f"{title}{book_txt}   ·   답안지 한 장   ·   {n}문항"

    cards = make_cards(words, icons_dir, kicker, title, card_footer)
    test = make_test(shuffled, kicker, title, test_footer, answers=False)
    ans = make_test(shuffled, kicker, title, ans_footer, answers=True)

    outputs = {
        "cards_png": outdir / f"{prefix}_cards_1page.png",
        "cards_pdf": outdir / f"{prefix}_cards_1page.pdf",
        "test_png": outdir / f"{prefix}_test_1page.png",
        "test_pdf": outdir / f"{prefix}_test_1page.pdf",
        "answers_png": outdir / f"{prefix}_answers_1page.png",
        "answers_pdf": outdir / f"{prefix}_answers_1page.pdf",
    }
    cards.save(outputs["cards_png"])
    save_pdf([cards], outputs["cards_pdf"], title)
    test.save(outputs["test_png"])
    save_pdf([test], outputs["test_pdf"], title)
    ans.save(outputs["answers_png"])
    save_pdf([ans], outputs["answers_pdf"], title)

    for path in outputs.values():
        extra = ""
        if path.suffix.lower() == ".png":
            im = Image.open(path)
            extra = f"  {im.size[0]}x{im.size[1]}"
        print(f"{path}  {path.stat().st_size} bytes{extra}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
