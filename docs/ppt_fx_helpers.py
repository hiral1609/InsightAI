from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from lxml import etree
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
PPT_ASSETS = ROOT / "ppt_assets"
SHOTS = ROOT / "screenshots"
PUB_IMAGES = ROOT.parent / "frontend" / "public" / "images"

BG_HERO_COBALT = PPT_ASSETS / "cobalt_bg_hero.jpg"
BG_TECH_COBALT = PPT_ASSETS / "cobalt_bg_tech.jpg"
BG_DASH_COBALT = PPT_ASSETS / "cobalt_bg_dash.jpg"
GRAD_BANNER_IMG = PPT_ASSETS / "cobalt_grad_banner.png"

ACROPOLIS_LOGO = PPT_ASSETS / "acropolis_logo_transparent.png"
IT_LOGO = PPT_ASSETS / "raw_2.png"

# Signature PnL-Global / Cobalt-Blue SaaS Palette
C_MIDNIGHT = RGBColor(5, 8, 26)
C_DARK_CARD = RGBColor(10, 16, 44)
C_COBALT_CARD = RGBColor(17, 29, 76)
C_WHITE = RGBColor(255, 255, 255)
C_MUTED = RGBColor(191, 212, 242)

C_BLUE = RGBColor(37, 99, 235)
C_BLUE_BRIGHT = RGBColor(59, 130, 246)
C_SKY = RGBColor(56, 189, 248)
C_CYAN = RGBColor(6, 182, 212)
C_INDIGO = RGBColor(99, 102, 241)
C_EMERALD = RGBColor(16, 185, 129)
C_AMBER = RGBColor(245, 158, 11)
C_ROSE = RGBColor(244, 63, 94)


def _load_16_9(path: Path, W=1600, H=900) -> np.ndarray:
    return np.array(Image.open(path).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)).astype(np.float32)


def _draw_candlestick_and_rings(im: Image.Image) -> Image.Image:
    W, H = im.size
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    # Subtle grid
    for x in range(0, W, 100):
        dr.line([(x, 0), (x, H)], fill=(59, 130, 246, 16), width=1)
    for y in range(0, H, 100):
        dr.line([(0, y), (W, y)], fill=(59, 130, 246, 16), width=1)
    # Floating holographic pie/donut ring right-bottom subtle
    dr.arc([1360, 590, 1480, 710], start=20, end=270, fill=(56, 189, 248, 42), width=16)
    dr.arc([1360, 590, 1480, 710], start=285, end=10, fill=(37, 99, 235, 38), width=16)
    # Faint upward chart line bottom right
    pts = [(980, 820), (1100, 760), (1200, 785), (1320, 680), (1440, 710), (1560, 580)]
    dr.line(pts, fill=(34, 211, 238, 48), width=3)
    for px, py in pts:
        dr.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(147, 197, 253, 80))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


def make_cobalt_backgrounds():
    W, H = 1600, 900
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    # 1. Midnight Cobalt Hero Photo (vibrant royal/cobalt blue blooms + hero holograms)
    h_src = _load_16_9(PUB_IMAGES / "hero-analytics.jpg", W, H)
    bg1 = np.zeros((H, W, 3), dtype=np.float32)
    bg1[:, :, 0] = 4 + 8 * nx
    bg1[:, :, 1] = 8 + 18 * nx
    bg1[:, :, 2] = 24 + 42 * (1 - ny * 0.4)
    # Blend hero holograms deeply tinted toward electric cobalt/cyan
    bg1 = bg1 * 0.42 + h_src * 0.58
    orb_c = np.exp(-(((nx - 0.72) ** 2) / 0.14 + ((ny - 0.35) ** 2) / 0.20))
    orb_l = np.exp(-(((nx - 0.16) ** 2) / 0.14 + ((ny - 0.55) ** 2) / 0.22))
    bg1[:, :, 0] += 12 * orb_c + 10 * orb_l
    bg1[:, :, 1] += 55 * orb_c + 34 * orb_l
    bg1[:, :, 2] += 135 * orb_c + 105 * orb_l
    _draw_candlestick_and_rings(Image.fromarray(np.clip(bg1, 0, 255).astype(np.uint8))).save(BG_HERO_COBALT, quality=92)

    # 2. Tech Banner Cobalt Photo (rich cobalt-indigo + cyan radial energy)
    t_src = _load_16_9(PUB_IMAGES / "tech-banner.jpg", W, H)
    bg2 = t_src * 0.50
    bg2[:, :, 0] += 8
    bg2[:, :, 1] += 24 + 55 * np.exp(-(((nx - 0.85) ** 2) / 0.18 + ((ny - 0.30) ** 2) / 0.24))
    bg2[:, :, 2] += 52 + 115 * np.exp(-(((nx - 0.85) ** 2) / 0.18 + ((ny - 0.30) ** 2) / 0.24))
    _draw_candlestick_and_rings(Image.fromarray(np.clip(bg2, 0, 255).astype(np.uint8))).save(BG_TECH_COBALT, quality=92)

    # 3. Dashboard Cobalt Blur Backdrop
    d_im = Image.open(SHOTS / "executive-dashboard.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    d_blur = np.array(d_im.filter(ImageFilter.GaussianBlur(radius=6))).astype(np.float32)
    bg3 = d_blur * 0.46
    bg3[:, :, 0] += 6
    bg3[:, :, 1] += 22 + 52 * np.exp(-(((nx - 0.78) ** 2) / 0.16 + ((ny - 0.72) ** 2) / 0.20))
    bg3[:, :, 2] += 48 + 118 * np.exp(-(((nx - 0.20) ** 2) / 0.18 + ((ny - 0.25) ** 2) / 0.20))
    _draw_candlestick_and_rings(Image.fromarray(np.clip(bg3, 0, 255).astype(np.uint8))).save(BG_DASH_COBALT, quality=92)

    # 4. Signature PnL-Global Purple-Indigo -> Bright Electric Blue -> Cyan Gradient Card Banner!
    gw, gh = 1400, 420
    gy, gx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    gnx, gny = gx / gw, gy / gh
    t = np.clip(0.75 * gnx + 0.25 * gny, 0, 1)
    # Stop 0: #2E1F7A (46, 31, 122) -> Stop 0.5: #2563EB (37, 99, 235) -> Stop 1.0: #06B6D4 / #38BDF8 (40, 185, 248)
    card = np.zeros((gh, gw, 3), dtype=np.float32)
    card[:, :, 0] = 46 * (1 - t) + 32 * t
    card[:, :, 1] = 31 * (1 - t) + 178 * t
    card[:, :, 2] = 126 * (1 - t) + 248 * t
    # Faint tech-banner glass watermark on left half
    ts = np.array(Image.open(PUB_IMAGES / "tech-banner.jpg").convert("RGB").resize((gw, gh), Image.Resampling.LANCZOS)).astype(np.float32)
    card = card * 0.80 + ts * 0.20
    card_im = Image.fromarray(np.clip(card, 0, 255).astype(np.uint8)).convert("RGBA")
    mask = Image.new("L", (gw, gh), 0)
    mdr = ImageDraw.Draw(mask)
    mdr.rounded_rectangle([0, 0, gw - 1, gh - 1], radius=34, fill=240)
    card_im.putalpha(mask)
    card_im.save(GRAD_BANNER_IMG)


def _set_shape_alpha(shape, alpha_pct: int):
    spPr = shape._element.spPr
    solidFill = spPr.find(qn("a:solidFill"))
    if solidFill is not None:
        srgb = solidFill.find(qn("a:srgbClr"))
        if srgb is not None:
            for old in srgb.findall(qn("a:alpha")):
                srgb.remove(old)
            el = etree.SubElement(srgb, qn("a:alpha"))
            el.set("val", str(alpha_pct * 1000))


def add_glass_card(slide, x, y, w, h, fill_rgb, border_rgb=None, border_pt=1.4, radius=0.08, alpha_pct=80):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    _set_shape_alpha(sh, alpha_pct)
    if border_rgb:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def add_pill(slide, x, y, w, h, text, fill_rgb, text_rgb=C_WHITE, font_pt=10.5, bold=True, border_rgb=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.5
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(1.2)
    else:
        sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Segoe UI"
    r.font.bold = bold
    r.font.size = Pt(font_pt)
    r.font.color.rgb = text_rgb
    return sh


def add_fit_picture(slide, img_path: Path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    pw = iw * ratio
    ph = ih * ratio
    px = x + (max_w - pw) / 2
    py = y + (max_h - ph) / 2
    return slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))


def add_text(slide, x, y, w, h, text, size=14, color=C_WHITE, bold=False, italic=False,
             align=PP_ALIGN.LEFT, font="Segoe UI", anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.bold = bold
    r.font.italic = italic
    r.font.size = Pt(size)
    r.font.color.rgb = color
    return tb


def add_split_heading(slide, x, y, w, h, white_part: str, glow_part: str, size=31, align=PP_ALIGN.CENTER):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r1 = p.add_run()
    r1.text = white_part
    r1.font.name = "Segoe UI"
    r1.font.bold = True
    r1.font.size = Pt(size)
    r1.font.color.rgb = C_WHITE
    r2 = p.add_run()
    r2.text = glow_part
    r2.font.name = "Segoe UI"
    r2.font.bold = True
    r2.font.size = Pt(size)
    r2.font.color.rgb = C_SKY
    return tb


def apply_slide_fx(slide, transition_type: str, anim_shape_ids: list[int]):
    sld = slide._element
    for tag in ("p:transition", "p:timing"):
        old = sld.find(qn(tag))
        if old is not None:
            sld.remove(old)

    tr = etree.Element(qn("p:transition"), spd="med", advClick="1")
    if transition_type == "fade":
        etree.SubElement(tr, qn("p:fade"))
    elif transition_type == "push_l":
        etree.SubElement(tr, qn("p:push"), dir="l")
    elif transition_type == "wipe_r":
        etree.SubElement(tr, qn("p:wipe"), dir="r")
    elif transition_type == "zoom":
        etree.SubElement(tr, qn("p:zoom"), dir="in")
    elif transition_type == "split":
        etree.SubElement(tr, qn("p:split"), orient="vert", dir="out")
    else:
        etree.SubElement(tr, qn("p:cover"), dir="l")
    sld.append(tr)

    if not anim_shape_ids:
        return

    cid = 1

    def next_id():
        nonlocal cid
        v = cid
        cid += 1
        return str(v)

    timing = etree.Element(qn("p:timing"))
    tnLst = etree.SubElement(timing, qn("p:tnLst"))
    root_par = etree.SubElement(tnLst, qn("p:par"))
    root_ctn = etree.SubElement(root_par, qn("p:cTn"), id=next_id(), dur="indefinite", restart="never", nodeType="tmRoot")
    root_child = etree.SubElement(root_ctn, qn("p:childTnLst"))

    seq = etree.SubElement(root_child, qn("p:seq"), concurrent="1", nextAc="seek")
    seq_ctn = etree.SubElement(seq, qn("p:cTn"), id=next_id(), dur="indefinite", nodeType="mainSeq")
    seq_child = etree.SubElement(seq_ctn, qn("p:childTnLst"))

    prev_cond = etree.SubElement(seq, qn("p:prevCondLst"))
    c_prev = etree.SubElement(prev_cond, qn("p:cond"), evt="onPrev", delay="0")
    etree.SubElement(etree.SubElement(c_prev, qn("p:tgtEl")), qn("p:sldTgt"))

    next_cond = etree.SubElement(seq, qn("p:nextCondLst"))
    c_next = etree.SubElement(next_cond, qn("p:cond"), evt="onNext", delay="0")
    etree.SubElement(etree.SubElement(c_next, qn("p:tgtEl")), qn("p:sldTgt"))

    outer_par = etree.SubElement(seq_child, qn("p:par"))
    outer_ctn = etree.SubElement(outer_par, qn("p:cTn"), id=next_id(), fill="hold")
    st0 = etree.SubElement(outer_ctn, qn("p:stCondLst"))
    etree.SubElement(st0, qn("p:cond"), evt="onBegin", delay="0")
    outer_child = etree.SubElement(outer_ctn, qn("p:childTnLst"))

    inner_par = etree.SubElement(outer_child, qn("p:par"))
    inner_ctn = etree.SubElement(inner_par, qn("p:cTn"), id=next_id(), fill="hold")
    st1 = etree.SubElement(inner_ctn, qn("p:stCondLst"))
    etree.SubElement(st1, qn("p:cond"), delay="0")
    inner_child = etree.SubElement(inner_ctn, qn("p:childTnLst"))

    for idx, spid in enumerate(anim_shape_ids):
        eff_par = etree.SubElement(inner_child, qn("p:par"))
        eff_ctn = etree.SubElement(
            eff_par, qn("p:cTn"),
            id=next_id(), presetID="10", presetClass="entr", presetSubtype="0",
            fill="hold", nodeType="withEffect"
        )
        etree.SubElement(etree.SubElement(eff_ctn, qn("p:stCondLst")), qn("p:cond"), delay=str(idx * 95))
        eff_child = etree.SubElement(eff_ctn, qn("p:childTnLst"))

        p_set = etree.SubElement(eff_child, qn("p:set"))
        cb1 = etree.SubElement(p_set, qn("p:cBhvr"))
        c1 = etree.SubElement(cb1, qn("p:cTn"), id=next_id(), dur="1", fill="hold")
        etree.SubElement(etree.SubElement(c1, qn("p:stCondLst")), qn("p:cond"), delay="0")
        etree.SubElement(etree.SubElement(cb1, qn("p:tgtEl")), qn("p:spTgt"), spid=str(spid))
        an = etree.SubElement(etree.SubElement(cb1, qn("p:attrNameLst")), qn("p:attrName"))
        an.text = "style.visibility"
        etree.SubElement(etree.SubElement(p_set, qn("p:to")), qn("p:strVal"), val="visible")

        anim_eff = etree.SubElement(eff_child, qn("p:animEffect"), transition="in", filter="fade")
        cb2 = etree.SubElement(anim_eff, qn("p:cBhvr"))
        etree.SubElement(cb2, qn("p:cTn"), id=next_id(), dur="380")
        etree.SubElement(etree.SubElement(cb2, qn("p:tgtEl")), qn("p:spTgt"), spid=str(spid))

    bldLst = etree.SubElement(timing, qn("p:bldLst"))
    for spid in anim_shape_ids:
        etree.SubElement(bldLst, qn("p:bldP"), spid=str(spid), grpId="0", animBg="1")

    sld.append(timing)
