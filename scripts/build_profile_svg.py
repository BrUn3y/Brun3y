#!/usr/bin/env python3
"""Combine the Monolith banner and published fitness panels into one SVG."""

from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
DESTINATION = ASSETS / 'profile-monolith.svg'
SVG_NS = 'http://www.w3.org/2000/svg'
STEPS_ID = 'google-health-steps-panel'
WIDTH = 1200
PADDING = 16
GAP = 12
ACTIVITY_TRANSLATIONS = {
    'carrera por la mañana': 'Morning run',
    'crossfit a la hora del almuerzo': 'Lunchtime CrossFit',
    'entrenamiento a la hora del almuerzo': 'Lunchtime workout',
    'entrenamiento con pesas a la hora d...': 'Weight training',
    'entrenamiento vespertino': 'Evening workout',
}
ACTIVITY_LABELS = {'[RUN]': 'Run', '[WALK]': 'Walk', '[RIDE]': 'Ride'}
PEAK_STEPS_CLASS = 'monolith-peak-steps'
HIGHLIGHT_STYLE = '''
    .monolith-latest-activity { animation: monolith-activity-glow 7s ease-in-out infinite; }
    .monolith-peak-steps {
      stroke: #d8e8ff;
      stroke-width: 2;
      stroke-opacity: .45;
      animation: monolith-steps-glow 9s ease-in-out infinite;
    }
    @keyframes monolith-activity-glow {
      0%, 100% { opacity: .06; }
      50% { opacity: .12; }
    }
    @keyframes monolith-steps-glow {
      0%, 100% { stroke-opacity: .3; }
      50% { stroke-opacity: .75; }
    }
    @media (prefers-reduced-motion: reduce) {
      .monolith-latest-activity, .monolith-peak-steps { animation: none; }
    }
  '''


def svg_tag(name):
    return f'{{{SVG_NS}}}{name}'


def format_fitness_log(panel):
    panel.set('aria-label', 'Personal System Logs. Public fitness activity from Strava.')
    first_activity = None
    for node in panel.findall(svg_tag('text')):
        if node.text == 'Personal Fitness Log':
            node.text = 'Personal System Logs'
        elif node.text == 'RECENT PUBLIC ACTIVITIES / NEWEST FIRST':
            node.text = 'FITNESS / RECENT PUBLIC ACTIVITIES / NEWEST FIRST'
        elif node.get('clip-path') == 'url(#activity-column)':
            if first_activity is None:
                first_activity = node
            kind = node.find(svg_tag('tspan'))
            name = (kind.tail or '').strip().casefold()
            label = ACTIVITY_TRANSLATIONS.get(name) or ACTIVITY_LABELS.get(kind.text, 'Workout')
            kind.tail = f' {label}'
    if first_activity is not None:
        panel_width = float(panel.attrib['viewBox'].split()[2])
        panel.insert(list(panel).index(first_activity), ET.Element(svg_tag('rect'), {
            'class': 'monolith-latest-activity', 'x': '2', 'y': f"{float(first_activity.attrib['y']) - 23:g}",
            'width': f'{panel_width - 4:g}', 'height': '55', 'fill': '#ff865a', 'opacity': '.09',
            'aria-hidden': 'true',
        }))


def highlight_peak_steps(panel):
    chart = panel.find(f".//{svg_tag('g')}[@id='google-health-steps']")
    if chart is None:
        return
    counts = {}
    for label in chart.iter(svg_tag('text')):
        value = (label.text or '').strip().replace(',', '')
        if label.get('text-anchor') == 'middle' and value.isascii() and value.isdecimal():
            counts[float(label.attrib['x'])] = int(value)

    peak_count = 1
    peak_bar = None
    for bar in chart.iter(svg_tag('rect')):
        classes = bar.get('class', '').split()
        if PEAK_STEPS_CLASS in classes:
            classes.remove(PEAK_STEPS_CLASS)
            if classes:
                bar.set('class', ' '.join(classes))
            else:
                bar.attrib.pop('class')
        center = float(bar.get('x', '0')) + float(bar.attrib['width']) / 2
        count = counts.get(center, 0)
        if count >= peak_count:
            peak_count, peak_bar = count, bar

    if peak_bar is not None:
        peak_bar.set('class', f"{peak_bar.get('class', '')} {PEAK_STEPS_CLASS}".strip())


def place_svg_panel(root: ET.Element, panel: ET.Element, left: int, top: int, width: int) -> int:
    if panel.tag != svg_tag('svg'):
        raise ValueError('Expected an SVG panel')
    _, _, source_width, source_height = panel.attrib['viewBox'].split()
    height = round(width * float(source_height) / float(source_width))
    panel.attrib.update(x=str(left), y=str(top), width=str(width), height=str(height))
    root.append(panel)
    return height


def place_panel(root, name, left, top, width, source=None):
    panel = ET.parse(source or ASSETS / name).getroot()
    if name == 'strava-widget.svg':
        format_fitness_log(panel)
    return place_svg_panel(root, panel, left, top, width)


def load_steps_panel(panel_path: Path | None) -> ET.Element | None:
    if panel_path is not None:
        panel = ET.parse(panel_path).getroot()
        if panel.tag != svg_tag('svg') or panel.get('id') != STEPS_ID:
            raise ValueError('Expected the Google Health steps panel')
        return panel
    if DESTINATION.exists():
        profile = ET.parse(DESTINATION).getroot()
        return profile.find(f"{svg_tag('svg')}[@id='{STEPS_ID}']")
    return None


def build_profile_svg(steps_panel: ET.Element | None = None, fitness_panel: Path | None = None) -> ET.Element:
    root = ET.Element(svg_tag('svg'), {'role': 'img', 'aria-labelledby': 'profile-title profile-description'})
    ET.SubElement(root, svg_tag('title'), {'id': 'profile-title'}).text = 'Edgar Bruney — Monolith personal profile'
    ET.SubElement(root, svg_tag('desc'), {'id': 'profile-description'}).text = (
        'Agentic AI Engineer, Cloud Architect, and Quantum Explorer. Personal System Logs with recent public fitness '
        'activities and 5K, 10K, and 21K running records from Strava.'
        + (' Daily steps for the last 10 completed days are from Google Health.' if steps_panel is not None else '')
    )
    ET.SubElement(root, svg_tag('style')).text = HIGHLIGHT_STYLE
    panel_width = WIDTH - 2 * PADDING
    banner_height = place_panel(root, 'profile-header-monolith.svg', 0, 0, WIDTH)
    log_top = banner_height + PADDING
    log_height = place_panel(root, 'strava-widget.svg', PADDING, log_top, panel_width, source=fitness_panel)
    records_top = log_top + log_height + GAP
    if steps_panel is not None:
        highlight_peak_steps(steps_panel)
        records_top += place_svg_panel(root, steps_panel, PADDING, records_top, panel_width) + GAP
    record_width = (panel_width - 2 * GAP) // 3
    record_height = max(
        place_panel(root, f'strava-pr-{distance}.svg', PADDING + index * (record_width + GAP), records_top, record_width)
        for index, distance in enumerate(('5k', '10k', '21k'))
    )
    height = records_top + record_height + PADDING
    root.attrib.update(width=str(WIDTH), height=str(height), viewBox=f'0 0 {WIDTH} {height}')
    root.insert(2, ET.Element(svg_tag('rect'), {
        'x': '0.5', 'y': str(banner_height - 1), 'width': str(WIDTH - 1),
        'height': str(height - banner_height + 0.5), 'fill': '#101214', 'stroke': '#515964',
    }))

    ids = [node.attrib['id'] for node in root.iter() if 'id' in node.attrib]
    if len(ids) != len(set(ids)):
        raise ValueError('The profile panels contain duplicate SVG IDs')
    return root


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--steps-panel', type=Path)
    parser.add_argument('--fitness-panel', type=Path)
    parser.add_argument('--output', type=Path, default=DESTINATION)
    args = parser.parse_args()
    ET.register_namespace('', SVG_NS)
    profile = build_profile_svg(load_steps_panel(args.steps_panel), args.fitness_panel)
    ET.indent(profile, space='  ')
    args.output.write_text(ET.tostring(profile, encoding='unicode') + '\n', encoding='utf-8')
    print(f'Updated {args.output.name}')
