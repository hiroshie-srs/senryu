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
DURATION = 213.6
END_FADE = (211.0, 213.5)
HIT_TIME = 164.14  # 「拳が合わさる」
LYRIC_LEAD = 0.3  # lyrics appear this much before the times in the lyric file
MOON_X = 600

UMB = (20, 420, 300, 830)        # umbrella in the stand, panel B2
MASK_B3 = (360, 120, 508, 470)   # mask on the wall, panel B3
STOOLS = (0, 430, 508, 853)      # stools, panel B3
MASK_M1 = (420, 200, 568, 440)   # mask, panel M1
RAIN = {"B1", "B2", "C10", "Y", "CATGO"}


SHOTS = [
    # ---------------- intro (song b: first lyric at 0:17.43)
    (0.0, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 455, 1590))),
    (6.0, "card", dict(p="B1", z=(1.0, 1.04))),
    # ---------------- Verse 1
    (17.43, "vclip", dict(clip="S1-1")),
    (20.18, "vclip", dict(clip="S1-2")),
    (24.06, "vclip", dict(clip="S1-3")),
    (27.01, "vclip", dict(clip="S1-4")),
    (30.61, "vclip", dict(clip="S1-5")),
    (33.0, "vclip", dict(clip="S1-6")),
    # ---------------- Pre-Chorus 1
    (37.62, "card", dict(p="B2", z=(1.0, 1.05), glow=True)),
    (40.81, "card", dict(p="K10", z=(1.0, 1.04))),
    (44.37, "vclip", dict(clip="S2-1")),
    (47.33, "fill", dict(p="T3", a=(415, 232, 831), b=(395, 232, 790))),
    (50.0, "card", dict(p="C3", z=(1.0, 0.97))),
    # ---------------- Chorus 1
    (54.79, "fill", dict(p="TALK", a=(836, 470, 1672), b=(836, 460, 1590)), "flash"),
    (58.17, "vclip", dict(clip="S2-2", x=MOON_X)),
    (61.55, "vclip", dict(clip="S2-3")),
    (64.47, "vclip", dict(clip="S2-4")),
    (68.0, "card", dict(p="B1", z=(1.0, 1.04))),
    (71.41, "card", dict(p="H10", z=(1.04, 1.0))),
    # ---------------- interlude
    (75.58, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590))),
    (81.06, "fill", dict(p="CATGO", a=(836, 470, 1672), b=(770, 500, 1590))),
    (85.59, "vclip", dict(clip="S3-1")),
    # ---------------- Verse 2
    (89.17, "vclip", dict(clip="S3-2")),
    (92.51, "card", dict(p="B2", crop=UMB, z=(1.04, 1.0))),
    (95.98, "vclip", dict(clip="S3-3")),
    (98.95, "vclip", dict(clip="S3-4")),
    (102.38, "vclip", dict(clip="S3-5")),
    (106.0, "card", dict(p="H10", z=(1.0, 1.04))),
    # ---------------- Pre-Chorus 2
    (109.40, "vclip", dict(clip="S4-1")),
    (112.63, "vclip", dict(clip="S4-2")),
    (116.50, "vclip", dict(clip="S4-3")),
    (119.61, "vclip", dict(clip="S4-4")),
    (123.29, "vclip", dict(clip="S4-5")),
    # ---------------- Chorus 2
    (126.96, "vclip", dict(clip="S4-6"), "flash"),
    (128.64, "vclip", dict(clip="S4-7")),
    (130.31, "vclip", dict(clip="S5-1", x=MOON_X)),
    (134.05, "vclip", dict(clip="S5-2")),
    (136.75, "vclip", dict(clip="S5-3")),
    (140.0, "card", dict(p="B1", z=(1.0, 1.04))),
    (143.84, "vclip", dict(clip="S5-4")),
    (147.49, "vclip", dict(clip="S5-5")),
    # ---------------- Bridge (the wet cat comes home)
    (151.14, "vclip", dict(clip="S6-1")),
    (154.01, "vclip", dict(clip="S6-2")),
    (157.74, "vclip", dict(clip="S6-3")),
    (159.46, "vclip", dict(clip="S6-4")),
    # 「カウンター越しに」: fists approach in gentle slow motion, meet exactly on HIT_TIME
    (161.18, "vclip", dict(clip="S6-5", sync=(1.83, HIT_TIME, 1.9), burst=(240, 370), nosnap=True)),
    (166.5, "fill", dict(p="FIST", a=(812, 420, 1420), b=(800, 400, 1300))),
    # ---------------- Chorus 3
    (170.01, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590)), "flash"),
    (173.32, "vclip", dict(clip="S7-1", x=MOON_X)),
    (176.59, "vclip", dict(clip="S7-2")),
    (179.85, "vclip", dict(clip="S7-3")),
    (183.4, "split", dict(ps=["B1", "B2", "B3"])),
    (187.02, "vclip", dict(clip="S7-4")),
    (190.5, "fill", dict(p="TALK", a=(836, 450, 1520), b=(836, 470, 1600))),
    # ---------------- Outro
    (193.96, "vclip", dict(clip="S7-5")),
    (196.16, "vclip", dict(clip="S7-6")),
    (198.4, "fill", dict(p="FIST", a=(836, 470, 1672), b=(820, 440, 1560))),
    (203.6, "card", dict(p="H10", z=(1.0, 1.03))),
    (206.0, "fill", dict(p="Y", a=(836, 455, 1590), b=(836, 470, 1672))),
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
    "2:14": "P0", "2:16": "P0", "2:23": "P0", "2:41": "P0", "2:44": "P0",
    "2:59": "P0", "3:07": "P0",
    "1:11": "P2",
    "3:13": "P3",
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
    (6.3, 15.8, "title"),
    (206.3, 212.6, "title"),
]

# dissolve length 1.6 s inside these ranges (intro / interlude / outro), 1.2 s elsewhere
LONG_XD = [(0.0, 17.0), (75.0, 89.0), (198.0, 999.0)]
