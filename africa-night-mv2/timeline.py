# -*- coding: utf-8 -*-
"""アフリカの夜 / HIROSHIE — shot list.

Each shot: (start_sec, layout, params). A shot lasts until the next one starts.
Cut times are snapped to the song's beat grid (136 BPM) by the renderer.

layouts
  card  : one panel floating on a blurred copy of itself.  p = panel, crop=(x0,y0,x1,y1) in panel px,
          z=(zoom_start, zoom_end), dx=(px drift), dy, h=card height
  fill  : full-frame still with a Ken Burns move. a/b = (cx, cy, width) in source px
  split : 2–3 panels side by side, sliding in.  ps = [panels]
  meet  : two cards slide in from the sides and touch.  ps = [left, right]
"""

TITLE = "アフリカの夜"
ARTIST = "HIROSHIE"
DURATION = 217.56
END_FADE = (215.0, 217.5)
HIT_TIME = 168.5  # 「拳が合わさる」
MOON_X = 600

UMB = (20, 420, 300, 830)        # umbrella in the stand, panel B2
MASK_B3 = (360, 120, 508, 470)   # mask on the wall, panel B3
STOOLS = (0, 430, 508, 853)      # stools, panel B3
MASK_M1 = (420, 200, 568, 440)   # mask, panel M1
RAIN = {"B1", "B2", "C10", "Y", "CATGO"}


SHOTS = [
    # ---------------- intro (new song: first lyric at 0:17.09)
    (0.0, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 455, 1590))),
    (10.3, "card", dict(p="B1", z=(1.0, 1.04))),
    # ---------------- Verse 1
    (17.09, "vclip", dict(clip="S1-1")),
    (20.37, "vclip", dict(clip="S1-2")),
    (23.80, "vclip", dict(clip="S1-3")),
    (26.69, "card", dict(p="H6", z=(1.04, 1.0))),
    (30.18, "vclip", dict(clip="S1-4")),
    (33.0, "vclip", dict(clip="S1-5")),
    # ---------------- Pre-Chorus 1
    (37.33, "card", dict(p="B2", z=(1.0, 1.05), glow=True)),
    (40.62, "card", dict(p="K10", z=(1.0, 1.04))),
    (44.24, "vclip", dict(clip="S2-1")),
    (47.40, "fill", dict(p="T3", a=(415, 232, 831), b=(395, 232, 790))),
    (50.0, "card", dict(p="C3", z=(1.0, 0.97))),
    # ---------------- Chorus 1
    (54.66, "fill", dict(p="TALK", a=(836, 470, 1672), b=(836, 460, 1590)), "flash"),
    (58.28, "vclip", dict(clip="S2-2", x=MOON_X)),
    (61.67, "vclip", dict(clip="S2-3")),
    (64.66, "fill", dict(p="Y", a=(330, 330, 760), b=(340, 335, 725))),
    (68.0, "card", dict(p="B1", z=(1.0, 1.04))),
    (71.54, "card", dict(p="H10", z=(1.04, 1.0))),
    # ---------------- interlude
    (75.58, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590))),
    (81.06, "fill", dict(p="CATGO", a=(836, 470, 1672), b=(770, 500, 1590))),
    (85.59, "vclip", dict(clip="S3-1")),
    # ---------------- Verse 2
    (89.63, "vclip", dict(clip="S3-2")),
    (92.77, "card", dict(p="B2", crop=UMB, z=(1.04, 1.0))),
    (96.20, "vclip", dict(clip="S3-3")),
    (99.16, "vclip", dict(clip="S3-4")),
    (102.66, "card", dict(p="H10", z=(1.0, 1.04))),
    (106.0, "fill", dict(p="SAV", a=(836, 470, 1672), b=(820, 500, 1590), dream=True, xd=1.6)),
    # ---------------- Pre-Chorus 2
    (109.58, "vclip", dict(clip="S4-1")),
    (112.93, "vclip", dict(clip="S4-2")),
    (116.64, "vclip", dict(clip="S4-3")),
    (119.77, "vclip", dict(clip="S4-4")),
    (123.46, "vclip", dict(clip="S4-5")),
    # ---------------- Chorus 2
    (127.15, "card", dict(p="H10", z=(1.0, 1.04)), "flash"),
    (130.39, "vclip", dict(clip="S5-1", x=MOON_X)),
    (133.78, "vclip", dict(clip="S5-2")),
    (137.06, "vclip", dict(clip="S5-3")),
    (140.0, "card", dict(p="B1", z=(1.0, 1.04))),
    (143.92, "vclip", dict(clip="S5-4")),
    (147.57, "vclip", dict(clip="S5-5")),
    # ---------------- Bridge (the wet cat comes home)
    (151.22, "vclip", dict(clip="S6-1")),
    (154.35, "vclip", dict(clip="S6-2")),
    (158.16, "vclip", dict(clip="S6-3")),
    (161.08, "vclip", dict(clip="S6-4")),
    (164.0, "fill", dict(p="TALK", a=(836, 470, 1672), b=(828, 455, 1590))),
    # fists meet in the clip at 1.83 s -> lands exactly on HIT_TIME
    (166.3, "vclip", dict(clip="S6-5", sync=(1.83, HIT_TIME), burst=(240, 370), nosnap=True)),
    # ---------------- Chorus 3
    (170.27, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590)), "flash"),
    (173.82, "vclip", dict(clip="S7-1", x=MOON_X)),
    (177.20, "vclip", dict(clip="S7-2")),
    (180.45, "vclip", dict(clip="S7-3")),
    (184.0, "split", dict(ps=["B1", "B2", "B3"])),
    (187.37, "vclip", dict(clip="S7-4")),
    (190.5, "fill", dict(p="TALK", a=(836, 450, 1520), b=(836, 470, 1600))),
    # ---------------- Outro
    (194.40, "vclip", dict(clip="S7-5")),
    (196.60, "vclip", dict(clip="S7-6")),
    (198.8, "fill", dict(p="FIST", a=(836, 470, 1672), b=(820, 440, 1560))),
    (203.8, "card", dict(p="H10", z=(1.0, 1.03))),
    (207.4, "fill", dict(p="Y", a=(836, 455, 1590), b=(836, 470, 1672))),
]

# lines that stay on screen until just before the next lyric
HOLD_TO_NEXT = {"拳が合わさる"}

# How each lyric line leaves the screen (from the reviewed timing sheet, column M).
#   P0 = as before (own fade-out, no hand-over)
#   P1 = stays until the next line starts, then hands over (0.3 s fade)   <- default
#   P2 = hand-over, shown 0.5 s longer      P3 = hand-over, shown 3.0 s longer
# Lines with P1–P3 also get a quicker lead-in (first character sharp in ~0.35 s).
LYRIC_PATTERN = {
    "0:30": "P0", "0:47": "P0", "1:04": "P0", "1:42": "P0", "1:59": "P0",
    "2:13": "P0", "2:17": "P0", "2:23": "P0", "2:44": "P0", "2:48": "P0",
    "3:00": "P0", "3:07": "P0",
    "1:11": "P2",
    "3:14": "P3",
}
HANDOVER = 0.3
EXTRA = {"P2": 0.5, "P3": 3.0}
# the last line scatters off screen instead of fading
SCATTER_LAST = True
SCATTER_DELAY = 1.0  # scatter starts this much later than the hand-over end

# lyric-video emphasis for key lines (everything else sits small at the bottom)
EMPHASIS = {
    "グラスの底のサバンナの月": ("side_gold", "グラスの底の", "サバンナの月"),
    "俺の秋がほどけてゆく": ("vertical",),
    "俺の秋が笑ってる": ("vertical",),
    "名前も知らないラフィキと": ("word", "ラフィキ"),
    "拳が合わさる": ("impact",),
    "知らない夜がいつもの夜に": ("center",),
    "もう一杯だけ 笑わせてくれ": ("finale",),
}

# wink on the mask (bridge) and the fist-bump touch get a small flash
EXTRA_FLASH = []
TITLE_CARDS = [  # (start, end, kind)
    (10.5, 16.6, "title"),
    (208.6, 216.4, "title"),
]

# dissolve length 1.6 s inside these ranges (intro / interlude / outro), 1.2 s elsewhere
LONG_XD = [(0.0, 17.0), (75.0, 89.0), (198.0, 999.0)]
