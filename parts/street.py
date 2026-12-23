"""Draws the hero's street as SVG: a sky that follows the hour, palms, the shop and the people in line.
Clothes and buildings stay away from green, orange and red, which only ever mean a wait on this site."""

SKIN = ["#f3cba8", "#8d5a3b", "#e0a67c", "#5f3a28", "#f0bf9a", "#b87b52"]
HAIR = ["#2a2030", "#1c1720", "#5b3a2a", "#201a24", "#d9b26a", "#2f2430"]
# top, trousers, hair style, what they carry, dress?, height
CAST = [
    ("#ff9fb8", "#1f2d55", "long", "phone", 0, 1.0), ("#3f5bb5", "#d9cdb8", "short", "tote", 0, 1.07),
    ("#ffd75e", "#34406b", "bun", "phone", 0, .95), ("#b9b3ee", "#b9b3ee", "long", "tote", 1, .98),
    ("#fdf6ea", "#26335e", "cap", "phone", 0, 1.05), ("#17223f", "#8b93b5", "afro", "", 0, 1.03),
    ("#7cc4e8", "#fdf6ea", "short", "dog", 0, 1.0), ("#d77fa8", "#d77fa8", "bun", "phone", 1, .93),
    ("#34406b", "#c9b8a0", "short", "phone", 0, 1.08), ("#ffc7d4", "#3f5bb5", "afro", "tote", 0, .97),
    ("#8f86d8", "#1f2d55", "cap", "", 0, 1.02), ("#ffe9a8", "#ffe9a8", "long", "phone", 1, .96),
    ("#5a78cf", "#17223f", "short", "tote", 0, 1.04), ("#ff9fb8", "#fdf6ea", "bun", "", 0, .94),
    ("#fdf6ea", "#8f86d8", "long", "phone", 0, 1.0), ("#26335e", "#d9cdb8", "cap", "tote", 0, 1.06),
    ("#b9b3ee", "#34406b", "short", "phone", 0, .99),
]


def person(i):
    top, legs, hair, prop, dress, h = CAST[i]
    skin, hc = SKIN[(i * 5 + 2) % 6], HAIR[(i * 7 + 1) % 6]
    if hair != "cap" and hc == "#d9b26a" and skin in ("#5f3a28", "#8d5a3b"): hc = HAIR[0]
    x = 1106 - i * 59
    o = ['<ellipse cx="1" cy="1" rx="23" ry="4" fill="#0f1b3a" opacity=".16"/>']
    if prop == "dog":
        o.append('<g fill="#c9a27a"><path d="M-46 -20q0-7 8-7h15l4-9 8 2 2 7-6 3v8q0 5-4 6v10h-5v-9h-10v9h-5v-11q-7-2-7-9z"/><path d="M-46-19q-7-3-6-11" fill="none" stroke="#c9a27a" stroke-width="4" stroke-linecap="round"/></g><path d="M-22-28L8-62" stroke="#17223f" stroke-width="1.6" fill="none"/>')
    if hair == "afro": o.append(f'<circle cx="1" cy="-115" r="20" fill="{hc}"/>')
    if hair == "long": o.append(f'<path d="M-13-114q-1 22-5 34h18v-34z" fill="{hc}"/>')
    leg = skin if dress else legs
    o.append(f'<path d="M-8-50V-5M9-50V-5" stroke="{leg}" stroke-width="{9 if dress else 13}"/><path d="M-14-7h11l7 4v3h-18zM3-7h11l7 4v3H3z" fill="#17223f"/>')
    o.append(f'<path d="M-3-104h11v12H-3z" fill="{skin}"/>')
    o.append(f'<path d="M-16-86q1-11 12-11h11q11 0 12 11l{"7 58h-48z" if dress else "0 40h-35z"}" fill="{top}"/>')
    if prop == "tote": o.append('<path d="M-1-94L-15-60" stroke="#e9dcc4" stroke-width="3"/><path d="M-27-62h19l2 25h-23z" fill="#fff6e3" stroke="#d9c8a8"/>')
    arm = "M1-86L4-64L20-72" if prop == "phone" else "M1-86L-1-55" if prop != "dog" else "M1-86L8-62"
    o.append(f'<path d="{arm}" fill="none" stroke="#0f1b3a" stroke-opacity=".17" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><path d="{arm}" fill="none" stroke="{top}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    if prop == "phone": o.append(f'<circle cx="21" cy="-73" r="5.5" fill="{skin}"/><rect x="20" y="-87" width="7" height="14" rx="2" fill="#0f1b3a" transform="rotate(12 23 -80)"/>')
    o.append(f'<circle cx="4" cy="-113" r="13.5" fill="{skin}"/>')
    if hair in ("short", "bun", "long"): o.append(f'<path d="M-10-112q-2-17 14-17 12 0 14 10-8 4-15 1-3 3-4 9z" fill="{hc}"/>')
    if hair == "bun": o.append(f'<circle cx="-7" cy="-127" r="7" fill="{hc}"/>')
    if hair == "cap": o.append(f'<path d="M-10-112q-1-16 14-16 13 0 14 11h9q2 4-2 4H-1z" fill="{"#17223f" if i % 2 else "#5a78cf"}"/>')
    return f'<g transform="translate({x} 396) scale({h})"><g class="p" style="--i:{i}">{"".join(o)}</g></g>'


def palm(x, y, s):
    fronds = "".join(f'<path d="M0 0Q{a} {b} {c} {d}Q{a*.7:.0f} {b+16} 0 0z"/>' for a, b, c, d in
                     [(-34, -30, -74, 6), (-22, -44, -52, -34), (4, -50, 22, -56), (34, -36, 70, -14), (30, -14, 58, 30), (-26, -6, -52, 34)])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0Q-8 130 4 {(396-y)/s:.0f}" fill="none" stroke="var(--trunk)" stroke-width="9"/><g fill="var(--palm)">{fronds}</g></g>'


def shop():
    stripes = "".join(f'<path d="M{1146+i*26} 188h26v34a13 13 0 0 1-26 0z" fill="{"#fff6ea" if i % 2 else "#ff9fb8"}"/>' for i in range(11))
    return f'''<g><rect x="1152" y="92" width="274" height="304" fill="#fbe3d6"/><rect x="1142" y="80" width="294" height="16" rx="3" fill="#f0c9bd"/>
<text x="1289" y="150" text-anchor="middle" class="sign">Bloom Matcha</text>
<rect x="1176" y="222" width="82" height="174" rx="4" fill="#26335e"/><rect x="1186" y="232" width="62" height="112" rx="3" class="glass"/><rect x="1240" y="306" width="4" height="26" rx="2" fill="#ffd75e"/>
<rect x="1278" y="232" width="128" height="104" rx="4" fill="#26335e"/><rect x="1286" y="240" width="112" height="88" rx="2" class="glass"/>
<g fill="#26335e"><path d="M1296 328v-22h20v22zM1322 328v-30h14v30zM1344 328v-16h24v16z" opacity=".5"/></g><rect x="1272" y="336" width="140" height="10" rx="3" fill="#f0c9bd"/>
<path d="M1284 396v-26h34v26zM1370 396v-26h34v26z" fill="#5a78cf"/><path d="M1301 372q-20-6-15-26 13 3 15 20 2-19 17-22 4 22-17 28zM1387 372q-20-6-15-26 13 3 15 20 2-19 17-22 4 22-17 28z" fill="var(--palm)"/>{stripes}</g>'''


def street(people=len(CAST)):
    far = "".join(f'<path d="M{x} 396V{396-h}h{w}v{h}z"/>' for x, w, h in
                  [(610, 34, 120), (650, 26, 168), (682, 40, 142), (728, 24, 206), (758, 34, 178), (798, 28, 132), (832, 44, 110)])
    return f'''<svg class="street" viewBox="0 0 1440 420" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<circle class="sun" cx="0" cy="0" r="44"/>
<path d="M0 330Q160 250 330 296T660 280T980 300T1440 262V420H0z" fill="var(--hill)"/><g fill="var(--far)">{far}</g><path d="M0 366Q240 320 520 352T1020 346T1440 340V420H0z" fill="var(--hill2)"/>
{palm(118, 158, .95)}{palm(214, 206, .72)}{palm(566, 150, .9)}{palm(986, 124, 1.0)}
<rect y="394" width="1440" height="26" fill="#f1dfc8"/>{shop()}
<g class="line">{"".join(person(i) for i in range(people - 1, -1, -1))}</g></svg>'''


def night():
    """The same street late on, with one person outside."""
    return street(1)
