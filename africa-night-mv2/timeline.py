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
ARTIST = "HIROSHIE。。。"
DURATION = 229.2
END_FADE = (226.0, 229.1)
HIT_TIME = 168.38  # 「拳が合わさる」
LYRIC_LEAD = 0.0  # lyrics appear this much before the times in the lyric file
MOON_X = 600

UMB = (20, 420, 300, 830)        # umbrella in the stand, panel B2
MASK_B3 = (360, 120, 508, 470)   # mask on the wall, panel B3
STOOLS = (0, 430, 508, 853)      # stools, panel B3
MASK_M1 = (420, 200, 568, 440)   # mask, panel M1
RAIN = {"B1", "B2", "C10", "Y", "CATGO"}


SHOTS = [
    # ---------------- intro (Ver5: song c, timetable image_listV5.xlsx column B)
    (0.0, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 455, 1590))),
    (6.0, "card", dict(p="B1", z=(1.0, 1.04))),
    # ---------------- Verse 1
    (15.21, "vclip", dict(clip="S1-1")),
    (18.65, "vclip", dict(clip="S1-2")),
    (22.20, "vclip", dict(clip="S1-3")),
    (25.25, "vclip", dict(clip="S1-4")),
    (28.71, "vclip", dict(clip="S1-7")),
    (30.63, "vclip", dict(clip="S1-5")),
    (32.55, "vclip", dict(clip="S1-6")),
    # ---------------- Pre-Chorus 1
    (36.38, "card", dict(p="B2", z=(1.0, 1.05), glow=True)),
    (39.50, "card", dict(p="K10", z=(1.0, 1.04))),
    (43.22, "vclip", dict(clip="S2-1")),
    (46.43, "fill", dict(p="T3", a=(415, 232, 831), b=(395, 232, 790))),
    (50.18, "card", dict(p="C3", z=(1.0, 0.97))),
    # ---------------- Chorus 1
    (53.93, "fill", dict(p="TALK5", a=(836, 470, 1672), b=(836, 460, 1590)), "flash"),
    (57.45, "vclip", dict(clip="S2-2", x=MOON_X)),
    (60.80, "vclip", dict(clip="S2-3")),
    # S2-4 (Hiroshie listening): stop before the glass cut at 2.17 s, then S2-6
    (64.12, "vclip", dict(clip="S2-4", clip_end=2.15)),
    (66.05, "vclip", dict(clip="S2-6")),
    (67.66, "card", dict(p="B1", z=(1.0, 1.04))),
    (71.19, "card", dict(p="H10", z=(1.04, 1.0))),
    # ---------------- interlude
    (75.76, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590))),
    (82.21, "fill", dict(p="CATGO", a=(836, 470, 1672), b=(770, 500, 1590))),
    (85.97, "vclip", dict(clip="S3-1")),
    (88.88, "vclip", dict(clip="S3-0", nosnap=True)),
    # ---------------- Verse 2
    (91.36, "vclip", dict(clip="S3-2")),
    (94.76, "card", dict(p="B2", crop=UMB, z=(1.04, 1.0))),
    (98.29, "vclip", dict(clip="S3-3")),
    (101.45, "vclip", dict(clip="S3-4")),
    (104.85, "vclip", dict(clip="S3-5")),
    (108.51, "card", dict(p="H10", z=(1.0, 1.04))),
    # ---------------- Pre-Chorus 2
    (112.17, "vclip", dict(clip="S4-1")),
    (115.56, "vclip", dict(clip="S4-2")),
    (119.40, "vclip", dict(clip="S4-3")),
    (122.60, "vclip", dict(clip="S4-4")),
    (126.41, "vclip", dict(clip="S4-5")),
    # ---------------- Chorus 2
    (130.23, "vclip", dict(clip="S4-6"), "flash"),
    (131.96, "vclip", dict(clip="S4-7")),
    (133.69, "vclip", dict(clip="S5-1", x=MOON_X)),
    (137.17, "vclip", dict(clip="S5-2")),
    (140.23, "vclip", dict(clip="S5-3")),
    (143.75, "card", dict(p="B1", z=(1.0, 1.04))),
    # leaves while 「俺の秋が笑ってる」 is sung; the cat starts walking when the interlude begins (2:31.0)
    (147.27, "vclip", dict(clip="S5-6")),
    (151.0, "vclip", dict(clip="S5-4", nosnap=True)),
    (152.9, "vclip", dict(clip="S5-5", nosnap=True)),
    # ---------------- Bridge (the wet cat comes home)
    (154.80, "vclip", dict(clip="S6-1")),
    (157.86, "vclip", dict(clip="S6-2")),
    (161.83, "vclip", dict(clip="S6-3")),
    (163.53, "vclip", dict(clip="S6-4")),
    # 「カウンター越しに」: fists approach in gentle slow motion, meet exactly on HIT_TIME
    (165.22, "vclip", dict(clip="S6-5", sync=(1.83, HIT_TIME, 2.0), burst=(240, 370), nosnap=True)),
    (170.7, "fill", dict(p="FIST5", a=(812, 420, 1420), b=(800, 400, 1300))),
    # ---------------- Chorus 3
    (176.14, "fill", dict(p="Y", a=(836, 470, 1672), b=(836, 470, 1590)), "flash"),
    (179.54, "vclip", dict(clip="S7-1", x=MOON_X)),
    (182.92, "vclip", dict(clip="S7-2")),
    (186.11, "vclip", dict(clip="S7-3")),
    (187.9, "vclip", dict(clip="S7-7", nosnap=True)),
    (189.67, "split", dict(ps=["B1", "B2", "B3"])),
    (193.22, "vclip", dict(clip="S7-4")),
    (196.85, "fill", dict(p="TALK25", a=(836, 450, 1520), b=(836, 470, 1600))),
    # ---------------- Outro: 「もう一杯だけ」 … break … 「笑わせてくれ」, then both scatter
    (200.48, "card", dict(p="M1", z=(1.0, 1.06))),
    (211.85, "vclip", dict(clip="S8-1")),
    (213.5, "vclip", dict(clip="S8-2", nosnap=True)),
    (215.65, "card", dict(p="H10", z=(1.0, 1.03))),
    (218.95, "fill", dict(p="Y", a=(836, 455, 1590), b=(836, 470, 1672))),
]

# lines that stay on screen until just before the next lyric
HOLD_TO_NEXT = {"拳が合わさる"}

# How each lyric line leaves the screen (from the reviewed timing sheet, column M).
#   P0 = as before (own fade-out, no hand-over)
#   P1 = stays until the next line starts, then hands over (0.3 s fade)   <- default
#   P2 = hand-over, shown 0.5 s longer      P3 = hand-over, shown 3.0 s longer
# Lines with P1–P3 also get a quicker lead-in (first character sharp in ~0.35 s).
LYRIC_PATTERN = {
    "0:28": "P0", "0:46": "P0", "1:04": "P0", "1:44": "P0", "2:02": "P0",
    "2:17": "P0", "2:20": "P0", "2:27": "P0", "2:45": "P0", "2:48": "P0",
    "3:06": "P0", "3:13": "P0",
    "1:11": "P2",
}
HANDOVER = 0.3
EXTRA = {"P2": 0.5, "P3": 3.0}
# the last line scatters off screen instead of fading
SCATTER_LAST = False
# the two closing lines stay up through the break and scatter together when S8-1 starts
FINALE_LINES = {"もう一杯だけ": 470, "笑わせてくれ": 600}
FINALE_SCATTER = (211.85, 214.85)
SCATTER_DELAY = 1.0  # scatter starts this much later than the hand-over end

# lyric-video emphasis for key lines (everything else sits small at the bottom)
EMPHASIS = {
    "グラスの底のサバンナの月": ("side_gold", "グラスの底の", "サバンナの月"),
    "俺の秋がほどけてゆく": ("vertical",),
    "俺の秋が笑ってる": ("vertical",),
    "名前も知らないラフィキと": ("word", "ラフィキ"),
    "拳が合わさる": ("impact",),
    "知らない夜がいつもの夜に": ("center",),
    "もう一杯だけ": ("finale",),
    "笑わせてくれ": ("finale",),
}

# wink on the mask (bridge) and the fist-bump touch get a small flash
EXTRA_FLASH = []
TITLE_CARDS = [  # (start, end, kind)
    (6.3, 14.6, "title"),
    (219.3, 227.5, "title"),
]

# dissolve length 1.6 s inside these ranges (intro / interlude / outro), 1.2 s elsewhere
LONG_XD = [(0.0, 17.0), (75.0, 89.0), (198.0, 999.0)]

# Every clip ends with 1–2 frames of a different shot; use each clip only up to just before that cut.
CLIP_END = {'S8-2': 2.358, 'S7-7': 2.08, 'S3-0': 2.154, 'S1-1': 4.877, 'S1-2': 2.493, 'S1-3': 4.207, 'S1-4': 2.655, 'S1-5': 4.207, 'S1-6': 2.611, 'S1-7': 2.583, 'S2-1': 2.399, 'S2-2': 1.773, 'S2-4': 2.113, 'S2-6': 1.574, 'S3-1': 2.525, 'S3-2': 1.669, 'S3-3': 3.037, 'S3-4': 1.794, 'S3-5': 2.416, 'S4-1': 2.526, 'S4-2': 1.489, 'S4-3': 2.149, 'S4-4': 1.87, 'S4-5': 2.584, 'S4-6': 1.905, 'S4-7': 1.236, 'S5-1': 2.036, 'S5-2': 1.399, 'S5-4': 2.711, 'S5-6': 2.417, 'S6-2': 3.864, 'S6-3': 1.702, 'S6-4': 1.454, 'S6-5': 2.867, 'S7-1': 3.322, 'S7-3': 1.878, 'S7-4': 2.001, 'S7-5': 1.407, 'S7-6': 2.0, 'S8-1': 1.87}
