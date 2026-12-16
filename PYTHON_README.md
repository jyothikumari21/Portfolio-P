# Jyothi Kumari — Python portfolio

This is a separate Python-authored version of the portfolio published on GitHub Pages. The existing repository and public website have not been changed.

## Preview the website

Extract the ZIP and open `docs/index.html` in your browser. Keep the `docs` folder intact so its images and charts load. Internet access is required for web fonts, the Folium map tiles and external project links.

## Edit and build using Python

Python 3.10+ is recommended. From the extracted project folder, run:

```bash
python -m pip install -r requirements.txt
python build.py --serve
```

Open http://127.0.0.1:8000. Press Ctrl+C to stop the preview server. Run `python build.py` to regenerate the deployable website without starting the server.

| Python source | Purpose |
| --- | --- |
| `portfolio.py` | All portfolio content and page components |
| `design.py` | Original colours, typography, spacing and responsive style rules as Python data |
| `components.py` | Reusable page and image-enlargement components |
| `chart_data.py` | Original cholera map locations and timeline data |
| `build.py` | Generates the page, styles, Folium map and Plotly timeline |
| `media/` | Original image assets |
| `docs/` | Generated, ready-to-host browser files |

The authored application code is Python. A browser necessarily receives HTML, CSS and JavaScript; the build generates those files automatically, including the library-generated interactive visualizations. No hand-written HTML, CSS or JavaScript file is needed to maintain this portfolio. Browser styling concepts are represented as Python style data. Existing linked interactive projects remain at their original published destinations.

## Publish separately

For a separate GitHub Pages repository, upload all extracted files and folders to the repository root, then enable Pages from the main branch and `/docs` folder. Do not overwrite the original portfolio until you have reviewed the new version.

## Verification and limitations

- Based on the latest published portfolio commit `c1a0ddaee2c601cd6c77af869b4a954580c55673` and the saved original images/data.
- Preserves six case studies, seven certification links, all eight main sections, original images, project metrics, and the latest education and contact edits. The original published Résumé link goes to Experience; that behavior is preserved without a download button.
- Rebuilds the cholera map with 489 recorded death locations and eight water pumps, and the timeline with both original 43-day series. The original static timeline is available as a fallback.
- Images enlarge via modern browser-native popovers; the original interactive chart is generated as an embedded Plotly page. These are small implementation differences from the original custom scripting.
- Python compilation, site generation, local asset references, internal anchors, case study counts and credential link counts passed. Browser navigation in the build environment was blocked, so visual equivalence and external link/map behavior have not been fully browser-tested.
- Reflex could not be installed in the build environment. A lightweight Python component renderer and static build were used to retain the original design and support GitHub Pages without a Python backend.
