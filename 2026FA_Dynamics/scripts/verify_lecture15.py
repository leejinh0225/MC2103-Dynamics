"""Verify the Lecture 15 sources, slide layout and the eight worked problems."""
from math import acos, atan2, degrees, hypot, isclose, pi, radians, sin, sqrt
import logging
from pathlib import Path
import re

from PIL import Image
from pypdf import PdfReader

logging.getLogger('pypdf').setLevel(logging.ERROR)
ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / 'site/lecture15.html').read_text(encoding='utf-8')
videos = [('overview', 'zhdwGg00YZk', 13, '0:43'),
          ('contents1', 'LRRhEGu98ss', 156, '8:32'),
          ('contents2', 'yD_gLxMUSeM', 205, '10:13'),
          ('problem_solving', 'DiznsXnjwpg', 478, '23:32'),
          ('summary', 'U7s0-6vpdb0', 23, '1:04')]
for name, vid, count, endpoint in videos:
    transcript = (ROOT / f'transcripts/lecture15/{name}.txt').read_text(encoding='utf-8')
    assert f'Video ID: {vid}\nLanguage: en\nCaptions: auto-generated' in transcript
    cues = re.findall(r'^\[(\d+:\d\d)\]', transcript, re.M)
    assert len(cues) == count and cues[-1] == endpoint and vid in html
    seconds = [60 * int(t.split(':')[0]) + int(t.split(':')[1]) for t in cues]
    assert seconds == sorted(seconds)

sections = dict(re.findall(r'<section class="source-section" id="slide-(\d+)"[^>]*>([\s\S]*?)</section>', html))
assert len(PdfReader(ROOT / 'lecture_notes/lecture15_note.pdf').pages) == 106
assert list(sections) == [f'{i:02}' for i in range(1, 107)]
for n, body in sections.items():
    assert f'slide-{n}.jpg' in body and body.count('<figure class="source-slide">') == 1
    assert ('Problem Solving' in body.split('</figcaption>')[0].split('<figcaption>')[-1]) == (n == "28" or 29 <= int(n) <= 51 or 78 <= int(n) <= 85)
    with Image.open(ROOT / f'site/assets/slides/lecture15/slide-{n}.jpg') as image:
        assert image.size == (1920, 1080)
for n in ('14', '22', '23', '47', '48', '50', '56', '59', '65', '72', '77', '82', '83', '91', '95', '97'):
    body = sections[n]
    assert body.index('</figure>') < body.index('원본 교정 · 적용 조건') < body.index('핵심 해설')

hero = html.split('<section class="hero">')[1].split('</section>')[0]
assert 'Week 15' in hero and '2026-12-09' in hero
assert re.findall(r'button button--primary" href="https://www.youtube.com/watch\?v=([^"]+)', hero) == [v[1] for v in videos[1:4]]
index = (ROOT / 'site/index.html').read_text(encoding='utf-8')
assert index.index('href="lecture12.html"') < index.index('href="lecture16.html"') < index.index('href="lecture13.html"') < index.index('href="lecture14.html"') < index.index('href="lecture15.html"')

def check_output(page, computed, display, tolerance):
    assert abs(computed - float(display)) <= tolerance, (page, computed, display)
    assert display in sections[str(page)], (page, display)


g = 9.81

# Gear pair: reflect A's inertia to B, then recover the tooth force from A.
gear_ratio = 0.1 / 0.25
inertia_a, inertia_b = 10 * 0.2**2, 3 * 0.08**2
alpha_b = 6 / (inertia_b + inertia_a * gear_ratio**2)
check_output(32, (600 * 2*pi/60) / alpha_b, '0.871', 0.0005)
check_output(32, inertia_a * gear_ratio * alpha_b / 0.25, '46.2', 0.05)

# Rolling transition: compare the impulse solution to forward integration for sample inputs.
initial, radius, friction = 3.2, 0.07, 0.21
rolling_time = 2 * initial / (7 * friction * g)
velocity = initial - friction * g * rolling_time
omega = 5 * friction * g * rolling_time / (2 * radius)
assert isclose(velocity, radius * omega) and isclose(velocity, 5 * initial / 7)
assert '2v₁/(7μₖg)' in sections['39'] and '5v₁/(7r)' in sections['42']

# Rotating rod and spheres: same total angular momentum, different total kinetic energy.
i1 = 0.4 + 2 * (2/5 * 0.1**2 + 0.15**2)
i2 = 0.4 + 2 * (2/5 * 0.1**2 + 0.60**2)
angular_speed = 6 * i1 / i2
check_output(48, angular_speed, '2.410', 0.0005)
check_output(50, 0.5 * (i1 * 6**2 - i2 * angular_speed**2), '4.88', 0.005)

# Attached mass and bar: use one total inertia in both post-impact energy terms.
combined = 7.5 * (0.8**2 / 12 + 0.1**2) + 0.04 * 0.5**2
speed_after = 11 / combined
rise_energy = g * (7.5 * 0.1 + 0.04 * 0.5)
check_output(58, speed_after, '22.68', 0.005)
check_output(60, sqrt(speed_after**2 - 2 * rise_energy / combined), '21.98', 0.005)

# Panel: reproduce the lecture's stated panel-only approximation.
inertia_panel = 10 * (0.5**2 / 6 + 0.25**2)
panel_speed = 4.5 / inertia_panel
check_output(73, panel_speed, '4.32', 0.005)
check_output(75, abs(10 * 0.25 * panel_speed - 11.25) / 0.0006, '750', 0.5)

# Restitution: solve for the normal impulse, independently of the two equations shown.
rod_inertia = 8 * 1.2**2 / 3
contact_impulse = (1 + 0.8) * 5 / (1/2 + 1.2**2 / rod_inertia)
check_output(82, contact_impulse * 1.2 / rod_inertia, '3.214', 0.0005)
check_output(82, abs(5 - contact_impulse / 2), '0.143', 0.0005)

# Tipping threshold computed from exact geometry before rounding.
height_rise = (1 - sin(radians(60))) / sqrt(2)
check_output(91, 4/3 * sqrt(3 * height_rise), '0.71081', 0.000005)

# Cup and panel: compute the maximum swing from the combined center of mass.
def cup_state(offset):
    inertia = 8 * (0.5**2/6 + 0.25**2) + 2 * (offset**2 + 0.25**2)
    return inertia, 2 * sqrt(2 * g * 0.5) * offset / inertia

inertia, cup_speed = cup_state(0.2)
check_output(101, cup_speed, '1.207', 0.0005)
check_output(105, cup_state(0.1)[1], '0.640', 0.0005)
height = 0.5 * inertia * cup_speed**2 / (10 * g)
angle = atan2(0.04, 0.25) + acos((0.25 - height) / hypot(0.04, 0.25))
check_output(103, degrees(angle), '26.0', 0.05)

print(f'LECTURE15_OK slides={len(sections)} english_cues={sum(v[2] for v in videos)} videos={len(videos)} problems=8')
