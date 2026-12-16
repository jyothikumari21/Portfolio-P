"""Build the entire portfolio from Python and optionally serve it locally.

Run: python build.py
Preview: python build.py --serve
"""
from pathlib import Path
import argparse
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import folium
import plotly.graph_objects as go
from components import element, render, render_styles
from design import RULES
from portfolio import portfolio
from chart_data import DEATH_LOCATIONS, WATER_PUMPS, TIMELINE_TRACES, TIMELINE_LAYOUT

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'docs'
FONTS = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400;1,600&family=IBM+Plex+Mono:wght@300;400;500&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap'


def build_map(path):
    m = folium.Map(location=[51.5133, -0.1367], zoom_start=16, tiles='OpenStreetMap')
    deaths = folium.FeatureGroup(name='Cholera Deaths').add_to(m)
    for location in DEATH_LOCATIONS:
        folium.CircleMarker(location=location, radius=3, color='red', weight=3,
                            fill=True, fill_color='red', fill_opacity=.6,
                            tooltip='Recorded cholera death location').add_to(deaths)
    pumps = folium.FeatureGroup(name='Water Pumps').add_to(m)
    for name, lat, lon in WATER_PUMPS:
        popup = render(element('div', element('b', name), element('br'), 'Water Pump', element('br'), f'Latitude: {lat:.5f}', element('br'), f' Longitude: {lon:.5f}'))
        folium.Marker(location=[lat, lon], popup=folium.Popup(popup, max_width=250),
                      tooltip=f'Click to explore: {name}',
                      icon=folium.Icon(color='blue', icon='tint', prefix='fa')).add_to(pumps)
    folium.LayerControl(position='topright', collapsed=False).add_to(m)
    m.save(str(path))


def build_timeline(path):
    fig = go.Figure(data=TIMELINE_TRACES, layout=TIMELINE_LAYOUT)
    fig.write_html(str(path), include_plotlyjs=True, config={'responsive': True, 'displaylogo': False}, auto_open=False)


def build():
    DIST.mkdir(exist_ok=True)
    shutil.copytree(ROOT / 'media', DIST / 'media', dirs_exist_ok=True)
    build_map(DIST / 'media' / 'cholera-map.html')
    build_timeline(DIST / 'media' / 'cholera-timeline.html')
    head = element('head',
                   element('meta', attrs={'charset': 'utf-8'}),
                   element('meta', attrs={'name': 'viewport', 'content': 'width=device-width, initial-scale=1'}),
                   element('meta', attrs={'name': 'description', 'content': 'Jyothi Kumari, business analysis and market research professional in Toronto. Explore analytics projects, career experience and skills.'}),
                   element('title', 'Jyothi Kumari | Business Analytics Portfolio'),
                   element('link', attrs={'rel': 'preconnect', 'href': 'https://fonts.googleapis.com'}),
                   element('link', attrs={'rel': 'stylesheet', 'href': FONTS}),
                   element('link', attrs={'rel': 'stylesheet', 'href': 'portfolio.css'}))
    page = element('html', head, portfolio(), attrs={'lang': 'en'})
    (DIST / 'index.html').write_text('<!DOCTYPE html>\n' + render(page), encoding='utf-8')
    (DIST / 'portfolio.css').write_text(render_styles(RULES), encoding='utf-8')
    (DIST / '.nojekyll').touch()
    print(f'Portfolio built: {DIST / "index.html"}')
    return DIST


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve', action='store_true', help='Run the local preview server after building')
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    directory = build()
    if args.serve:
        handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
        server = ThreadingHTTPServer(('127.0.0.1', args.port), handler)
        print(f'Open http://127.0.0.1:{args.port} in your browser. Press Ctrl+C to stop.')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.server_close()
