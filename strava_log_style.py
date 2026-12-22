"""Shared Monolith SVG components for the public fitness log."""

from xml.sax.saxutils import escape

SURFACE = '#141618'
PANEL = '#1b1f23'
LINE = '#424a53'
INK = '#ecf1f5'
MUTED = '#b4bfca'
ACCENT = '#ff865a'


def text(x, y, value, *, size=17, color=INK, bold=False, end=False):
    weight = ' font-weight="700"' if bold else ''
    anchor = ' text-anchor="end"' if end else ''
    return f'  <text x="{x}" y="{y}" font-size="{size}" fill="{color}"{weight}{anchor}>{escape(str(value))}</text>\n'


def panel(width, height, tab, title, subtitle):
    return f'''<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(title)}. Data from Strava." font-family="ui-monospace, Menlo, Consolas, monospace">
  <path d="M.5.5H{width-20}L{width-.5} 20v{height-20.5}H.5Z" fill="{SURFACE}" stroke="{LINE}"/>
  <path d="M1 34h{width-2}" stroke="{LINE}"/>
  <path d="M16 34V6h174l11 11v17Z" fill="{PANEL}" stroke="{LINE}"/>
  <path d="M16 6h174" stroke="{INK}" stroke-width="2"/>
  <path d="m27 16 4 4-4 4m8 0h5" fill="none" stroke="{MUTED}" stroke-width="1.5"/>
''' + text(49, 24, tab, size=13, bold=True) + text(width-20, 24, 'STRAVA', size=13, color=ACCENT, bold=True, end=True) + text(24, 66, title, size=25, bold=True) + text(24, 88, subtitle, size=14, color=MUTED)


def footer(width, height, label):
    return (
        f'  <path d="M1 {height-32}h{width-2}" stroke="{LINE}"/>\n'
        + text(24, height-11, label, size=13, color=MUTED)
        + text(width-20, height-11, 'SOURCE: STRAVA', size=13, color=MUTED, end=True)
        + '</svg>\n'
    )


def record_panel(distance, records):
    width, height = 400, 342
    svg = panel(width, height, f'PR_{distance}.LOG', f'{distance} Personal Records', 'FASTEST PUBLIC RUNS')
    if not records:
        svg += text(24, 144, 'No public runs in this category.', size=16, color=MUTED)

    for rank, record in enumerate(records, start=1):
        top = 103 + (rank - 1) * 65
        svg += f'  <path d="M24 {top}h352" stroke="{LINE}"/>\n'
        svg += f'  <rect x="24" y="{top+13}" width="34" height="28" fill="{PANEL}" stroke="{LINE}"/>\n'
        svg += text(31, top+32, f'{rank:02d}', size=17, color=ACCENT if rank == 1 else MUTED, bold=True)
        svg += text(72, top+23, record['time'], size=20, bold=True)
        svg += text(72, top+43, f"{record['pace']}  |  {record['date']}", size=16, color=MUTED)
        if record['hr']:
            svg += text(72, top+59, f"AVG HR: {record['hr']}", size=14, color=MUTED)

    return svg + footer(width, height, f'{len(records):02d} RECORDS')
