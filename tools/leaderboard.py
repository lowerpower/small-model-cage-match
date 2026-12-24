#!/usr/bin/env python3
"""Draw images/3090-leaderboard.png: every model that ran on the RTX 3090 (24 GB), ranked on tries 1 and 2 of the 12 problems.

Scores come from results/*.json, so the chart follows the graded answers. Run it from the repo root after grading:
    pip install cairocffi
    python3 tools/leaderboard.py
"""
import json, math, os
import cairocffi as cairo

# model, the answers set it ran in on the 3090, the name on the chart, peak VRAM in GB with 64K context (q8_0 KV cache)
BOARD = [
    ('glimmer15iq2', 'glimmer-lowbit', 'Muse Glimmer 1.5 30B, 2-bit IQ2_XXS', 8.5),
    ('glimmer15iq3', 'glimmer-lowbit', 'Muse Glimmer 1.5 30B, 3-bit IQ3_XXS', 10.9),
    ('glimmer15', 'part8', 'Muse Glimmer 1.5 30B, 4-bit (Meta INT4)', 15.0),
    ('sabinoema15', 'remix', 'Sabi-Noema 1.5 27B, 4-bit (Qwen3.8 + LoopRes)', 19.8),
    ('inkling2', 'part6', 'Inkling 2 Mini, 4-bit', 18.0),
    ('qwen38', 'part4', 'Qwen3.8 27B, 4-bit', 17.8),
    ('stock', 'match', 'Qwen4 35B-A3B, 4-bit (stock)', 21.2),
    ('ista', 'match', 'Qwen4 35B-A3B, 3-bit (ISTA GSQ-RCO)', 14.6),
    ('muse30', 'gauntlet', 'Muse Glimmer 30B (first release), 4-bit', 16.0),
    ('gemma31qat', 'gauntlet', 'Gemma 4 31B, 4-bit QAT', 20.9),
    ('gemma31', 'gauntlet', 'Gemma 4 31B, 4-bit', 21.8),
    ('bonsai25', 'part4', 'Ternary Bonsai 2.5 27B, 1.76-bit', 9.9),
    ('gptoss20high', 'part3', 'gpt-oss 20B, high reasoning', 12.2),
    ('qwen36dense', 'gauntlet', 'Qwen3.6 27B, 4-bit', 17.9),
    ('qwen36', 'gauntlet', 'Qwen3.6 35B-A3B, 4-bit', 21.5),
    ('gptoss20', 'part3', 'gpt-oss 20B, medium reasoning', 12.2),
    ('cascade3', 'cascade3', 'Nemotron Cascade 3 30B-A3B, 4-bit', 21.0),
    ('gemma12', 'part4', 'Gemma 4 12B, 4-bit QAT', 7.7),
    ('gemma26', 'gauntlet', 'Gemma 4 26B-A4B, 4-bit', 17.3),
    ('fable', 'match', 'Fable-5 Coding Distill (Qwen4), 4-bit', 19.2),
    ('opus27', 'gauntlet', 'Qwen3.5 27B Opus distill, 4-bit', 16.9),
    ('bonsai1', 'gauntlet', 'Bonsai 27B, 1-bit', 6.5),
    ('loyal6gb', 'remix', 'Loyal 6GB (Qwen3.8 27B), ternary', 8.6),
    ('glm47', 'gauntlet', 'GLM-4.7-Flash, 4-bit', 19.1),
    ('gemmae4b', 'gauntlet', 'Gemma 4 E4B, 4-bit', 4.2),
    ('r1d14', 'part5', 'DeepSeek R1 Distill 14B, 4-bit', 15.1),
    ('qwen35s', 'gauntlet', 'Qwen3.5 9B, 4-bit', 6.6),
    ('deepseek4', 'part5', 'DeepSeek V4 Pro distill 4B (uncensored)', 4.3),
    ('deepseek9orig', 'part5', 'DeepSeek V4 Pro distill 9B (original)', 6.6),
    ('r1d7', 'part5', 'DeepSeek R1 Distill 7B, 6-bit', 7.9),
    ('deepseek9', 'part5', 'DeepSeek V4 Pro distill 9B (uncensored)', 8.0)
]


def score(model, set_name):
    rows = [r for r in json.load(open(os.path.join('results', set_name + '.json'))) if r['model'] == model and r['try'] <= 2]
    if len(rows) != 24:
        raise SystemExit(f'{model} has {len(rows)} graded answers for tries 1-2 in results/{set_name}.json, expected 24')
    return sum(r['passed'] for r in rows)


def draw(entries, path):
    S, W, ROW, TOP, BOT = 2, 1400, 30, 150, 92
    H = TOP + ROW * len(entries) + BOT
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * S, H * S)
    c = cairo.Context(surf)
    c.scale(S, S)
    rgb = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    c.set_source_rgb(*rgb('#ffffff'))
    c.paint()

    def text(s, x, y, size, col='#191919', bold=False, align='left'):
        c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size)
        adv = c.text_extents(s)[4]
        x -= adv if align == 'right' else adv / 2 if align == 'center' else 0
        c.set_source_rgb(*rgb(col))
        c.move_to(x, y)
        c.show_text(s)

    L, X0, X1, VR, BH, R = 40, 440, W - 170, W - 40, 18, 4
    bottom = TOP + ROW * len(entries)
    text('The 3090 Leaderboard', L, 58, 34, bold=True)
    text('Every model that fit one 24 GB RTX 3090 at 64K context. 12 coding problems, 2 tries each, graded by tests the model never sees.', L, 92, 15, '#666666')
    text('Problems solved, of 24', X0, TOP - 18, 13, '#666666')
    text('VRAM', VR, TOP - 18, 13, '#666666', align='right')
    for t in (0, 6, 12, 18, 24):
        x = X0 + (X1 - X0) * t / 24
        c.set_source_rgb(*rgb('#e7e7e7'))
        c.set_line_width(1)
        c.move_to(x + .5, TOP - 6)
        c.line_to(x + .5, bottom + 4)
        c.stroke()
        text(str(t), x, bottom + 22, 12, '#666666', align='center')
    for i, (name, solved, vram) in enumerate(entries):
        cy = TOP + i * ROW + ROW / 2
        text(name, X0 - 14, cy + 5, 14, align='right')
        w = (X1 - X0) * solved / 24
        if w > 0:                                   # square at the baseline, 4px rounded at the end
            y, r = cy - BH / 2, min(R, w)
            c.new_path()
            c.move_to(X0, y)
            c.line_to(X0 + w - r, y)
            c.arc(X0 + w - r, y + r, r, -math.pi / 2, 0)
            c.line_to(X0 + w, y + BH - r)
            c.arc(X0 + w - r, y + BH - r, r, 0, math.pi / 2)
            c.line_to(X0, y + BH)
            c.close_path()
            c.set_source_rgb(*rgb('#257de0'))
            c.fill()
        text(str(solved), X0 + w + 8, cy + 5, 14, bold=True)
        text(f'{vram:.1f} GB', VR, cy + 5, 14, '#666666', align='right')
    text('Ties are ordered by VRAM, lowest first. Glimmer 1.5 and Inkling 2 Mini ran 5 tries; their first 2 are shown. VRAM is the peak with a 64K q8_0 KV cache.', L, bottom + 52, 12.5, '#666666')
    text("llama.cpp 08c00f2be (Sabi-Noema and Loyal on their makers' patched builds). Answers, tests and grader: github.com/lowerpower/small-model-cage-match", L, bottom + 72, 12.5, '#666666')
    surf.write_to_png(path)


if __name__ == '__main__':
    entries = sorted(((name, score(m, s), vram) for m, s, name, vram in BOARD), key=lambda e: (-e[1], e[2]))
    os.makedirs('images', exist_ok=True)
    draw(entries, 'images/3090-leaderboard.png')
    for name, solved, vram in entries:
        print(f'{solved:3d}/24  {vram:5.1f} GB  {name}')
