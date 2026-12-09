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
LYRIC_LEAD = 0.0  # lyrics appear this much before the times in the lyric file
MOON_X = 600

UMB = (20, 420, 300, 830)        # umbrella in the stand, panel B2
MASK_B3 = (360, 120, 508, 470)   # mask on the wall, panel B3
STOOLS = (0, 430, 508, 853)      # stools, panel B3
MASK_M1 = (420, 200, 568, 440)   # mask, panel M1
RAIN = {"B1", "B2", "C10", "Y", "CATGO"}


SHOTS = [
    # ---------------- intro (song b, timetable from image_list.xlsx column B)
    (0.0, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 455, 1590))),
    (6.0, "card", dict(p="B1", z=(1.0, 1.04))),
    # ---------------- Verse 1
    (17.43, "vclip", dict(clip="S1-1")),
    (19.68, "vclip", dict(clip="S1-2")),
    (23.56, "vclip", dict(clip="S1-3")),
    (26.51, "vclip", dict(clip="S1-4")),
    (30.11, "vclip", dict(clip="S1-7")),
    (31.30, "vclip", dict(clip="S1-5")),
    (32.50, "vclip", dict(clip="S1-6")),
    # ---------------- Pre-Chorus 1
    (37.12, "card", dict(p="B2", z=(1.0, 1.05), glow=True)),
    (40.31, "card", dict(p="K10", z=(1.0, 1.04))),
    (43.87, "vclip", dict(clip="S2-1")),
    (46.83, "fill", dict(p="T3", a=(415, 232, 831), b=(395, 232, 790))),
    (49.5, "card", dict(p="C3", z=(1.0, 0.97))),
    # ---------------- Chorus 1
    (54.29, "fill", dict(p="TALK", a=(836, 470, 1672), b=(836, 460, 1590)), "flash"),
    (57.67, "vclip", dict(clip="S2-2", x=MOON_X)),
    # S2-3: first 1.4 s only (its tail looks the same as the start of S2-4)
    (61.05, "vclip", dict(clip="S2-3", clip_end=1.4)),
    # S2-4: only the smiling part (before the finger-pointing at ~0.8 s), then S2-6
    (63.97, "vclip", dict(clip="S2-4", clip_end=0.5)),
    (65.4, "vclip", dict(clip="S2-6")),
    (67.5, "card", dict(p="B1", z=(1.0, 1.04))),
    (70.91, "card", dict(p="H10", z=(1.04, 1.0))),
    # ---------------- interlude
    (75.08, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590))),
    (80.56, "fill", dict(p="CATGO", a=(836, 470, 1672), b=(770, 500, 1590))),
    (85.09, "vclip", dict(clip="S3-1")),
    # ---------------- Verse 2
    (88.67, "vclip", dict(clip="S3-2")),
    (92.01, "card", dict(p="B2", crop=UMB, z=(1.04, 1.0))),
    (95.48, "vclip", dict(clip="S3-3")),
    (98.45, "vclip", dict(clip="S3-4")),
    (101.88, "vclip", dict(clip="S3-5")),
    (105.5, "card", dict(p="H10", z=(1.0, 1.04))),
    # ---------------- Pre-Chorus 2
    (108.90, "vclip", dict(clip="S4-1")),
    (112.13, "vclip", dict(clip="S4-2")),
    (116.00, "vclip", dict(clip="S4-3")),
    (119.11, "vclip", dict(clip="S4-4")),
    (122.79, "vclip", dict(clip="S4-5")),
    # ---------------- Chorus 2
    (126.46, "vclip", dict(clip="S4-6"), "flash"),
    (128.14, "vclip", dict(clip="S4-7")),
    (129.81, "vclip", dict(clip="S5-1", x=MOON_X)),
    (133.55, "vclip", dict(clip="S5-2")),
    (136.25, "vclip", dict(clip="S5-3")),
    (139.5, "card", dict(p="B1", z=(1.0, 1.04))),
    # leaves while 「俺の秋が笑ってる」 is sung; the cat starts walking when the interlude begins (2:27.75)
    (143.34, "vclip", dict(clip="S5-6")),
    (147.75, "vclip", dict(clip="S5-4", nosnap=True)),
    (149.2, "vclip", dict(clip="S5-5", nosnap=True)),
    # ---------------- Bridge (the wet cat comes home)
    (150.64, "vclip", dict(clip="S6-1")),
    (153.51, "vclip", dict(clip="S6-2")),
    (157.24, "vclip", dict(clip="S6-3")),
    (159.21, "vclip", dict(clip="S6-4")),
    # 「カウンター越しに」: fists approach in gentle slow motion, meet exactly on HIT_TIME (unchanged)
    (161.18, "vclip", dict(clip="S6-5", sync=(1.83, HIT_TIME, 1.9), burst=(240, 370), nosnap=True)),
    (166.5, "fill", dict(p="FIST", a=(812, 420, 1420), b=(800, 400, 1300))),
    # ---------------- Chorus 3
    (169.51, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590)), "flash"),
    (172.82, "vclip", dict(clip="S7-1", x=MOON_X)),
    (176.09, "vclip", dict(clip="S7-2")),
    (179.35, "vclip", dict(clip="S7-3")),
    (182.9, "split", dict(ps=["B1", "B2", "B3"])),
    (186.52, "vclip", dict(clip="S7-4")),
    (190.0, "fill", dict(p="TALK", a=(836, 450, 1520), b=(836, 470, 1600))),
    # ---------------- Outro
    (193.46, "card", dict(p="M1", z=(1.0, 1.04))),
    (197.9, "vclip", dict(clip="S8-1")),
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
    "0:30": "P0", "0:46": "P0", "1:03": "P0", "1:41": "P0", "1:59": "P0",
    "2:13": "P0", "2:16": "P0", "2:23": "P0", "2:40": "P0", "2:44": "P0",
    "2:59": "P0", "3:06": "P0",
    "1:10": "P2",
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
