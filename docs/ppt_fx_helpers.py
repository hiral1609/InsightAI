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

BG_HERO_PHOTO = PPT_ASSETS / "showcase_photo_hero.jpg"
BG_TECH_PHOTO = PPT_ASSETS / "showcase_photo_tech.jpg"
BG_DASH_PHOTO = PPT_ASSETS / "showcase_photo_dash.jpg"
BG_LIGHT_PRISM = PPT_ASSETS / "showcase_photo_light.jpg"

ACROPOLIS_LOGO = PPT_ASSETS / "acropolis_logo_transparent.png"
IT_LOGO = PPT_ASSETS / "raw_2.png"

C_DARK_CARD = RGBColor(16, 13, 42)
C_LIGHT_CARD = RGBColor(255, 255, 255)
C_WHITE = RGBColor(255, 255, 255)
C_INK = RGBColor(15, 23, 42)
C_MUTED_LIGHT = RGBColor(219, 228, 240)
C_MUTED_DARK = RGBColor(51, 65, 85)

C_VIOLET = RGBColor(139, 92, 246)
C_PURPLE = RGBColor(124, 58, 237)
C_INDIGO = RGBColor(79, 70, 229)
C_CYAN = RGBColor(6, 182, 212)
C_SKY = RGBColor(56, 189, 248)
C_EMERALD = RGBColor(16, 185, 129)
C_AMBER = RGBColor(245, 158, 11)
C_ROSE = RGBColor(244, 63, 94)
C_CORAL = RGBColor(251, 146, 120)


def _load_fit_16_9(path: Path, W=1600, H=900) -> np.ndarray:
    im = Image.open(path).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    return np.array(im).astype(np.float32)


def _add_tech_grid_and_nodes(pil_im: Image.Image, line_rgba, node_rgba, light_mode=False) -> Image.Image:
    W, H = pil_im.size
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(overlay)
    for x in range(0, W, 90):
        dr.line([(x, 0), (x, H)], fill=line_rgba, width=1)
    for y in range(0, H, 90):
        dr.line([(0, y), (W, y)], fill=line_rgba, width=1)
    pts = [(120, 140), (260, 80), (1440, 130), (1510, 310), (1380, 760), (190, 780), (920, 820)]
    for i in range(0, len(pts) - 1, 2):
        dr.line([pts[i], pts[i + 1]], fill=node_rgba, width=2)
    r = 5 if light_mode else 6
    for px, py in pts:
        dr.ellipse([px - r, py - r, px + r, py + r], fill=node_rgba)
    return Image.alpha_composite(pil_im.convert("RGBA"), overlay).convert("RGB")


def make_photo_backgrounds():
    W, H = 1600, 900
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H

    hero_src = _load_fit_16_9(PUB_IMAGES / "hero-analytics.jpg", W, H)
    bg1 = hero_src * 0.56
    bg1[:, :, 0] += 18 * (1 - nx) + 45 * np.exp(-(((nx - 0.18) ** 2) / 0.14 + ((ny - 0.25) ** 2) / 0.18))
    bg1[:, :, 2] += 36 + 65 * np.exp(-(((nx - 0.18) ** 2) / 0.14 + ((ny - 0.25) ** 2) / 0.18))
    _add_tech_grid_and_nodes(Image.fromarray(np.clip(bg1, 0, 255).astype(np.uint8)),
                             (139, 92, 246, 22), (56, 189, 248, 85)).save(BG_HERO_PHOTO, quality=92)

    tech_src = _load_fit_16_9(PUB_IMAGES / "tech-banner.jpg", W, H)
    bg2 = tech_src * 0.50
    bg2[:, :, 0] += 16 + 48 * np.exp(-(((nx - 0.85) ** 2) / 0.16 + ((ny - 0.82) ** 2) / 0.18))
    bg2[:, :, 2] += 34 + 78 * np.exp(-(((nx - 0.50) ** 2) / 0.30 + ((ny - 0.20) ** 2) / 0.25))
    _add_tech_grid_and_nodes(Image.fromarray(np.clip(bg2, 0, 255).astype(np.uint8)),
                             (56, 189, 248, 22), (167, 139, 250, 90)).save(BG_TECH_PHOTO, quality=92)

    dash_im = Image.open(SHOTS / "executive-dashboard.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    dash_blur = np.array(dash_im.filter(ImageFilter.GaussianBlur(radius=6))).astype(np.float32)
    bg3 = dash_blur * 0.52
    bg3[:, :, 0] += 20 + 55 * np.exp(-(((nx - 0.80) ** 2) / 0.18 + ((ny - 0.15) ** 2) / 0.18))
    bg3[:, :, 2] += 35 + 85 * np.exp(-(((nx - 0.20) ** 2) / 0.22 + ((ny - 0.85) ** 2) / 0.20))
    _add_tech_grid_and_nodes(Image.fromarray(np.clip(bg3, 0, 255).astype(np.uint8)),
                             (16, 185, 129, 22), (16, 185, 129, 85)).save(BG_DASH_PHOTO, quality=92)

    tech_soft = np.array(
        Image.open(PUB_IMAGES / "tech-banner.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=4))
    ).astype(np.float32)
    pastel = np.zeros((H, W, 3), dtype=np.float32)
    pastel[:, :, 0] = 242 - 18 * nx
    pastel[:, :, 1] = 240 + 6 * (1 - ny)
    pastel[:, :, 2] = 255
    bg4 = pastel * 0.84 + tech_soft * 0.16
    orb1 = np.exp(-(((nx - 0.88) ** 2) / 0.08 + ((ny - 0.14) ** 2) / 0.10))
    orb2 = np.exp(-(((nx - 0.12) ** 2) / 0.09 + ((ny - 0.86) ** 2) / 0.11))
    bg4[:, :, 0] -= 28 * orb1 + 10 * orb2
    bg4[:, :, 1] -= 10 * orb1 - 6 * orb2
    _add_tech_grid_and_nodes(Image.fromarray(np.clip(bg4, 0, 255).astype(np.uint8)),
                             (99, 102, 241, 20), (124, 58, 237, 55), light_mode=True).save(BG_LIGHT_PRISM, quality=92)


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


def add_glass_card(slide, x, y, w, h, fill_rgb, border_rgb=None, border_pt=1.5, radius=0.06, alpha_pct=84):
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


def add_pill(slide, x, y, w, h, text, fill_rgb, text_rgb=C_WHITE, font_pt=10.5, bold=True):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.5
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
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
        etree.SubElement(etree.SubElement(eff_ctn, qn("p:stCondLst")), qn("p:cond"), delay=str(idx * 100))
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
        etree.SubElement(cb2, qn("p:cTn"), id=next_id(), dur="400")
        etree.SubElement(etree.SubElement(cb2, qn("p:tgtEl")), qn("p:spTgt"), spid=str(spid))

    bldLst = etree.SubElement(timing, qn("p:bldLst"))
    for spid in anim_shape_ids:
        etree.SubElement(bldLst, qn("p:bldP"), spid=str(spid), grpId="0", animBg="1")

    sld.append(timing)
