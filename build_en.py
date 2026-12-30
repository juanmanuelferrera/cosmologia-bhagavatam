#!/usr/bin/env python3
"""Build 'The Universe of the Śrīmad-Bhāgavatam' (two-column Q&A encyclopedia edition) via WeasyPrint."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams_en"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "book_en.html"
PDF_OUT = ROOT / "The-Universe-of-Srimad-Bhagavatam.pdf"


def load_svg(name: str) -> str:
    svg = (DIAG / name).read_text(encoding="utf-8").strip()
    svg = re.sub(r'\s+width="[^"]+"', "", svg, count=1)
    svg = re.sub(r'\s+height="[^"]+"', "", svg, count=1)
    return svg


def img_uri(name: str) -> str:
    return (ASSETS / name).resolve().as_uri()


def font_uri(name: str) -> str:
    return (FONTS / name).resolve().as_uri()


def build_css() -> str:
    return f"""
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Regular.otf")}') format('opentype');
  font-weight: 400;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Italic.otf")}') format('opentype');
  font-weight: 400;
  font-style: italic;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-Medium.otf")}') format('opentype');
  font-weight: 500;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-MediumItalic.otf")}') format('opentype');
  font-weight: 500;
  font-style: italic;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-SemiBold.otf")}') format('opentype');
  font-weight: 600;
  font-style: normal;
}}
@font-face {{
  font-family: 'EB Garamond';
  src: url('{font_uri("EBGaramond-SemiBoldItalic.otf")}') format('opentype');
  font-weight: 600;
  font-style: italic;
}}

/* Trim matching The Vedic World: 170 x 240 mm */
@page {{
  size: 170mm 240mm;
  margin: 15.5mm 14mm 15.5mm 16mm;
  background: #FFFFFF;
  @bottom-center {{
    content: counter(page);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8.1pt;
    color: #5E5650;
  }}
}}

@page :left {{
  margin: 15.5mm 16mm 15.5mm 14mm;
  @top-left {{
    content: "The Universe of the Śrīmad-Bhāgavatam";
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8pt;
    font-style: italic;
    color: #5E5650;
    border-bottom: 0.4pt solid #D9C08A;
    padding-bottom: 1.5mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    width: 100%;
  }}
  @top-right {{
    content: string(entry-title);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 7.2pt;
    font-weight: 500;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: #6E2C10;
    border-bottom: 0.4pt solid #D9C08A;
    padding-bottom: 1.5mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    white-space: nowrap;
  }}
}}

@page :right {{
  margin: 15.5mm 14mm 15.5mm 16mm;
  @top-left {{
    content: string(entry-title);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 7.2pt;
    font-weight: 500;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: #6E2C10;
    border-bottom: 0.4pt solid #D9C08A;
    padding-bottom: 1.5mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    white-space: nowrap;
  }}
  @top-right {{
    content: "The Universe of the Śrīmad-Bhāgavatam";
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8pt;
    font-style: italic;
    color: #5E5650;
    border-bottom: 0.4pt solid #D9C08A;
    padding-bottom: 1.5mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    width: 100%;
  }}
}}

@page coverpage {{
  margin: 0;
  background: #22140E;
  @top-left {{ content: none; border: none; }}
  @top-right {{ content: none; border: none; }}
  @bottom-center {{ content: none; }}
}}

@page frontpage {{
  margin: 20mm 17mm 20mm 17mm;
  background: #FFFFFF;
  @top-left {{ content: none; border: none; }}
  @top-right {{ content: none; border: none; }}
  @bottom-center {{ content: none; }}
}}

@page tocpage {{
  margin: 19mm 16mm 19mm 16mm;
  background: #FFFFFF;
  @top-left {{ content: none; border: none; }}
  @top-right {{ content: none; border: none; }}
  @bottom-center {{
    content: counter(page, lower-roman);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8.3pt;
    color: #5E5650;
  }}
}}

* {{
  box-sizing: border-box;
}}

html, body {{
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  color: #1E1A17;
  font-family: 'EB Garamond', Georgia, serif;
  font-size: 8.8pt;
  line-height: 1.32;
  hyphens: auto;
  -webkit-font-smoothing: antialiased;
}}

/* CSS diamond ornaments (EB Garamond lacks Unicode diamond/star glyphs) */
.ornament {{
  text-align: center;
  margin: 2.2mm 0 0.6mm 0;
  line-height: 1;
}}

.ornament-line {{
  display: inline-block;
  width: 15mm;
  height: 0.45pt;
  background: #A8823A;
  vertical-align: middle;
}}

.ornament-diamond {{
  display: inline-block;
  width: 2mm;
  height: 2mm;
  background: #A8823A;
  transform: rotate(45deg);
  margin: 0 3mm;
  vertical-align: middle;
}}

.ornament-cover .ornament-line {{
  width: 18mm;
  background: #A8823A;
}}

.ornament-cover .ornament-diamond {{
  width: 2.3mm;
  height: 2.3mm;
  background: #D9C08A;
}}

/* Cover: The Vedic World espresso and gold style */
.cover {{
  page: coverpage;
  position: relative;
  width: 170mm;
  height: 240mm;
  background: #22140E;
  overflow: hidden;
  page-break-after: always;
  text-align: center;
  color: #EFE4CF;
}}

.cover-frame {{
  position: absolute;
  top: 8.5mm;
  left: 8.5mm;
  right: 8.5mm;
  bottom: 8.5mm;
  border: 0.75pt solid #A8823A;
}}

.cover-corner {{
  position: absolute;
  width: 2.6mm;
  height: 2.6mm;
  background: #A8823A;
  transform: rotate(45deg);
}}
.cover-corner.tl {{ top: -1.3mm; left: -1.3mm; }}
.cover-corner.tr {{ top: -1.3mm; right: -1.3mm; }}
.cover-corner.bl {{ bottom: -1.3mm; left: -1.3mm; }}
.cover-corner.br {{ bottom: -1.3mm; right: -1.3mm; }}

.cover-inner {{
  position: absolute;
  top: 22mm;
  left: 16mm;
  right: 16mm;
  bottom: 18mm;
}}

.cover-kicker {{
  font-size: 10.5pt;
  font-weight: 500;
  letter-spacing: 0.34em;
  text-transform: uppercase;
  color: #D9C08A;
  margin-bottom: 5mm;
}}

.cover-title {{
  font-size: 27pt;
  font-weight: 500;
  line-height: 1.14;
  letter-spacing: 0.08em;
  color: #EFE4CF;
  margin: 0 0 3.5mm 0;
  text-transform: uppercase;
}}

.cover-subtitle {{
  font-size: 12.6pt;
  font-style: italic;
  font-weight: 400;
  line-height: 1.3;
  color: #EFE4CF;
  margin: 3.5mm auto 2.5mm auto;
  max-width: 122mm;
}}

.cover-meta {{
  font-size: 7.3pt;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: #C9B282;
  margin: 0 0 10mm 0;
}}

.cover-medallion {{
  width: 84mm;
  height: 84mm;
  margin: 0 auto 12mm auto;
  border-radius: 50%;
  border: 1.3pt solid #A8823A;
  padding: 2mm;
  background: #2C1A12;
}}

.cover-medallion img {{
  display: block;
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  object-position: center center;
}}

.cover-author {{
  position: absolute;
  bottom: 10mm;
  left: 0;
  right: 0;
  text-align: center;
}}

.cover-author-main {{
  font-size: 8.8pt;
  font-weight: 500;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: #EFE4CF;
  margin-bottom: 2mm;
}}

.cover-author-sub {{
  font-size: 7.2pt;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: #C9B282;
}}

/* Front matter (Half-title + Colophon) */
.front-page {{
  page: frontpage;
  page-break-after: always;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 196mm;
}}

.half-title {{
  margin-top: 66mm;
  text-align: center;
}}

.half-title-kicker {{
  font-size: 8.3pt;
  font-weight: 500;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: #A8823A;
  margin-bottom: 3.5mm;
}}

.half-title h1 {{
  font-size: 23pt;
  font-weight: 500;
  line-height: 1.18;
  color: #6E2C10;
  margin: 0 0 2mm 0;
}}

.half-title p {{
  font-size: 10.4pt;
  font-style: italic;
  color: #5E5650;
  margin: 2mm 0 0 0;
}}

.colophon {{
  border-top: 0.6pt solid #A8823A;
  padding-top: 4.2mm;
  font-size: 8.3pt;
  line-height: 1.46;
  color: #5E5650;
}}

.colophon p {{
  margin: 0 0 2mm 0;
  text-align: left;
}}

.colophon strong {{
  color: #6E2C10;
  font-weight: 600;
}}

/* Table of Contents */
.toc-page {{
  page: tocpage;
  page-break-after: always;
}}

.toc-kicker {{
  font-size: 7.3pt;
  font-weight: 500;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: #A8823A;
  margin: 0 0 1.6mm 0;
}}

.toc-title {{
  font-size: 22pt;
  font-weight: 500;
  color: #6E2C10;
  margin: 0 0 4mm 0;
  padding-bottom: 2.2mm;
  border-bottom: 0.8pt solid #A8823A;
  line-height: 1.1;
}}

.toc-list {{
  list-style: none;
  margin: 0;
  padding: 0;
}}

.toc-item {{
  margin: 0 0 2.4mm 0;
  padding-bottom: 1.9mm;
  border-bottom: 0.35pt dotted #D9C08A;
  break-inside: avoid;
}}

.toc-item a {{
  display: block;
  text-decoration: none;
  border-bottom: none;
  color: #1E1A17;
  hyphens: none;
}}

.toc-item a::after {{
  content: target-counter(attr(href), page);
  font-family: 'EB Garamond', Georgia, serif;
  font-size: 9.6pt;
  font-weight: 600;
  color: #6E2C10;
  float: right;
  margin-left: 4mm;
}}

.toc-num {{
  display: inline-block;
  width: 21mm;
  font-size: 7.1pt;
  font-weight: 500;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: #A8823A;
  white-space: nowrap;
  hyphens: none;
}}

.toc-label {{
  font-size: 10.3pt;
  font-weight: 500;
  color: #1E1A17;
  hyphens: none;
}}

.toc-sub {{
  display: block;
  margin-left: 21mm;
  margin-top: 0.35mm;
  font-size: 8.1pt;
  font-style: italic;
  color: #5E5650;
  hyphens: none;
}}

/* Encyclopedia Entries */
.entry {{
  page-break-before: always;
}}

.entry-kicker {{
  font-size: 7.2pt;
  font-weight: 500;
  letter-spacing: 0.19em;
  text-transform: uppercase;
  color: #A8823A;
  margin: 0 0 1.2mm 0;
  hyphens: none;
}}

h1.entry-title {{
  string-set: entry-title content();
  font-size: 19.5pt;
  font-weight: 500;
  line-height: 1.12;
  color: #6E2C10;
  margin: 0 0 1.2mm 0;
  hyphens: none;
}}

.entry-subtitle {{
  font-size: 10.5pt;
  font-style: italic;
  font-weight: 400;
  line-height: 1.26;
  color: #1E1A17;
  margin: 0 0 1mm 0;
  hyphens: none;
}}

.entry-meta {{
  font-size: 7.9pt;
  color: #5E5650;
  margin: 0 0 2.2mm 0;
  hyphens: none;
}}

/* Questions & Answers band */
.qa-band {{
  background: #FAF6EE;
  border-top: 0.7pt solid #A8823A;
  border-bottom: 0.4pt solid #A8823A;
  padding: 2mm 2.8mm 1.9mm 2.8mm;
  margin: 1.6mm 0 2.2mm 0;
  break-inside: avoid;
}}

.band-label {{
  font-size: 7pt;
  font-weight: 500;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 0 0 1.6mm 0;
  padding-bottom: 0.8mm;
  border-bottom: 0.35pt solid #D9C08A;
  hyphens: none;
}}

.qa-cols {{
  column-count: 2;
  column-gap: 5.5mm;
  column-rule: 0.3pt solid #D9C08A;
}}

.qa-item {{
  margin: 0 0 1.7mm 0;
  break-inside: avoid;
}}

.qa-item:last-child {{
  margin-bottom: 0;
}}

.qa-q {{
  font-size: 8.3pt;
  font-weight: 600;
  line-height: 1.24;
  color: #6E2C10;
  margin: 0 0 0.35mm 0;
  text-align: left;
  hyphens: none;
}}

.qa-a {{
  font-size: 8.15pt;
  line-height: 1.28;
  color: #241F1B;
  margin: 0;
  text-align: left;
}}

/* Section band label */
.section-bar {{
  font-size: 7.2pt;
  font-weight: 500;
  letter-spacing: 0.17em;
  text-transform: uppercase;
  color: #6E2C10;
  border-bottom: 0.45pt solid #D9C08A;
  padding-bottom: 0.8mm;
  margin: 2.6mm 0 1.8mm 0;
  break-after: avoid;
  hyphens: none;
}}

/* Two-column encyclopedia flow */
.two-col {{
  column-count: 2;
  column-gap: 5.5mm;
  column-rule: 0.35pt solid #D9C08A;
  margin: 0 0 2mm 0;
}}

.two-col p {{
  margin: 0 0 1.05mm 0;
  text-align: justify;
  text-indent: 0.9em;
  orphans: 3;
  widows: 3;
}}

.two-col p.first-para,
.two-col h2 + p,
.two-col h3 + p,
.two-col ul + p {{
  text-indent: 0;
}}

/* Safe span-based drop cap (avoids WeasyPrint 70.0 ::first-letter float AssertionError) */
.dc {{
  float: left;
  font-weight: 500;
  font-size: 26pt;
  line-height: 0.78;
  padding: 1.8pt 3.2pt 0 0;
  color: #6E2C10;
}}

.two-col h2 {{
  font-size: 7.6pt;
  font-weight: 500;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 2.8mm 0 1mm 0;
  break-after: avoid;
  hyphens: none;
  text-indent: 0;
}}

.two-col h2.first-h2 {{
  margin-top: 0;
}}

.two-col h3 {{
  font-size: 9.1pt;
  font-weight: 600;
  font-style: italic;
  color: #1E1A17;
  margin: 2mm 0 0.65mm 0;
  break-after: avoid;
  hyphens: none;
}}

.two-col ul {{
  margin: 0.6mm 0 1.6mm 0;
  padding-left: 3.4mm;
  list-style: none;
}}

.two-col li {{
  position: relative;
  margin-bottom: 0.85mm;
  text-align: left;
  font-size: 8.6pt;
  line-height: 1.3;
  orphans: 2;
  widows: 2;
}}

.two-col li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8pt;
  position: absolute;
  left: -2.9mm;
  top: 0;
}}

.two-col li strong {{
  font-weight: 600;
  color: #1E1A17;
}}

/* Concrete Facts & Curiosities box */
.curio-box {{
  background: #F6EFE2;
  border-left: 1.8pt solid #A8823A;
  padding: 1.6mm 2.8mm 1.5mm 2.8mm;
  margin: 1.5mm 0 1.6mm 0;
  break-inside: avoid;
}}

.curio-title {{
  font-size: 7pt;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 0 0 1.1mm 0;
  hyphens: none;
}}

.curio-box ul {{
  margin: 0;
  padding-left: 3.4mm;
  list-style: none;
}}

.curio-box li {{
  position: relative;
  font-size: 8.55pt;
  line-height: 1.33;
  margin-bottom: 0.85mm;
  text-align: left;
}}

.curio-box li:last-child {{
  margin-bottom: 0;
}}

.curio-box li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8pt;
  position: absolute;
  left: -2.8mm;
  top: 0;
}}

/* Full-width IN THE TEXTS panel */
.texts-panel {{
  border-top: 0.6pt solid #A8823A;
  border-bottom: 0.35pt solid #A8823A;
  padding: 1.5mm 0 1.5mm 0;
  margin: 1.5mm 0 1.6mm 0;
  break-inside: avoid;
}}

.texts-heading {{
  text-align: center;
  font-size: 7pt;
  font-weight: 500;
  letter-spacing: 0.19em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 0 0 1.8mm 0;
  break-after: avoid;
}}

.texts-cols {{
  column-count: 2;
  column-gap: 5.5mm;
  column-rule: 0.3pt solid #D9C08A;
}}

.texts-single {{
  max-width: 128mm;
  margin: 0 auto;
}}

.text-quote {{
  margin: 0 0 1.8mm 0;
  padding: 0 0 0 2.6mm;
  border-left: 1.2pt solid #D9C08A;
  break-inside: avoid;
}}

.text-quote:last-child {{
  margin-bottom: 0;
}}

.text-quote p {{
  margin: 0 0 0.6mm 0;
  font-size: 8.15pt;
  line-height: 1.3;
  font-style: italic;
  text-align: left;
  color: #241F1B;
}}

.text-quote p.cite {{
  font-size: 7.3pt;
  font-style: normal;
  color: #5E5650;
  text-align: right;
  margin: 0;
}}

.text-quote p.cite a {{
  color: #6E2C10;
  border-bottom: none;
}}

/* What You Take Away closing summary box */
.takeaway-box {{
  background: #F6EFE2;
  border-top: 0.55pt solid #A8823A;
  border-bottom: 0.55pt solid #A8823A;
  border-left: 2.1pt solid #6E2C10;
  padding: 1.6mm 3mm 1.5mm 3mm;
  margin: 1.5mm 0 1mm 0;
  break-inside: avoid;
}}

.takeaway-title {{
  font-size: 7.1pt;
  font-weight: 500;
  letter-spacing: 0.17em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 0 0 1.1mm 0;
  hyphens: none;
}}

.takeaway-box p {{
  font-size: 8.6pt;
  line-height: 1.33;
  text-align: left;
  margin: 0 0 0.85mm 0;
}}

.takeaway-box p:last-child {{
  margin-bottom: 0;
}}

/* Full-width figures and illustrations */
figure.hero-fig {{
  margin: 1.4mm 0 1.8mm 0;
  break-inside: avoid;
}}

figure.hero-fig img {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 39mm;
  object-fit: cover;
  border: 0.35pt solid #D9C08A;
}}

figure.hero-fig.compact img {{
  max-height: 31mm;
}}

figure.hero-fig figcaption {{
  font-size: 7.2pt;
  font-style: italic;
  color: #5E5650;
  text-align: right;
  margin-top: 0.8mm;
  line-height: 1.25;
}}

figure.svg-fig {{
  margin: 1.5mm 0 1.7mm 0;
  padding: 1.2mm 1.6mm 1mm 1.6mm;
  border: 0.4pt solid #D9C08A;
  background: #FFFDFA;
  break-inside: avoid;
}}

figure.svg-fig svg {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 56mm;
}}

figure.svg-fig.compact svg {{
  max-height: 45mm;
}}

figure.svg-fig figcaption {{
  font-size: 7.4pt;
  font-style: italic;
  color: #5E5650;
  text-align: center;
  margin-top: 1mm;
  line-height: 1.28;
}}

figure.svg-fig figcaption strong {{
  font-style: normal;
  font-weight: 600;
  color: #6E2C10;
}}

/* Full-width tables */
table {{
  width: 100%;
  border-collapse: collapse;
  margin: 2.2mm 0 2.6mm 0;
  font-size: 8.1pt;
  line-height: 1.3;
  break-inside: avoid;
}}

table.allow-break {{
  break-inside: auto;
  font-size: 7.4pt;
  line-height: 1.25;
  margin: 1.8mm 0 2.4mm 0;
}}

table.allow-break tr {{
  break-inside: avoid;
}}

thead th {{
  background: #F6EFE2;
  color: #6E2C10;
  font-weight: 600;
  font-size: 7.1pt;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  text-align: left;
  padding: 1.5mm 2mm;
  border-top: 0.6pt solid #A8823A;
  border-bottom: 0.75pt solid #A8823A;
}}

tbody td {{
  padding: 1.3mm 2mm;
  border-bottom: 0.35pt solid #E3D6BC;
  vertical-align: top;
}}

tbody tr:nth-child(even) td {{
  background: #FBF7EF;
}}

a {{
  color: #6E2C10;
  text-decoration: none;
  border-bottom: 0.25pt solid #D9C08A;
}}

/* Two-column glossary */
.glossary-cols {{
  column-count: 2;
  column-gap: 5.8mm;
  column-rule: 0.35pt solid #D9C08A;
  margin: 1.5mm 0 2.6mm 0;
}}

.glossary-item {{
  margin-bottom: 1.55mm;
  padding-bottom: 1.2mm;
  border-bottom: 0.3pt dotted #D9C08A;
  break-inside: avoid;
  font-size: 8.05pt;
  line-height: 1.3;
  text-align: left;
}}

.glossary-item strong {{
  font-weight: 600;
  color: #6E2C10;
}}

.small-note {{
  font-size: 7.7pt;
  font-style: italic;
  color: #5E5650;
  line-height: 1.34;
  margin-top: 1.6mm;
}}
"""


ORNAMENT = '<div class="ornament"><span class="ornament-line"></span><span class="ornament-diamond"></span><span class="ornament-line"></span></div>'
ORNAMENT_COVER = '<div class="ornament ornament-cover"><span class="ornament-line"></span><span class="ornament-diamond"></span><span class="ornament-line"></span></div>'


def build_html() -> str:
    fig1 = load_svg("fig1_brahmanda_14_lokas.svg")
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig3 = load_svg("fig3_jambudvipa_mapa.svg")
    fig4 = load_svg("fig4_himalayas_dos_escalas.svg")
    fig5 = load_svg("fig5_kala_cakra_marcos.svg")
    fig6 = load_svg("fig6_australia_akarsana.svg")
    fig7 = load_svg("fig7_torre_densidades.svg")
    fig8 = load_svg("fig8_prabhupada_acintya.svg")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>The Universe of the Śrīmad-Bhāgavatam</title>
  <style>{build_css()}</style>
</head>
<body>

<!-- COVER -->
<section class="cover">
  <div class="cover-frame">
    <span class="cover-corner tl"></span>
    <span class="cover-corner tr"></span>
    <span class="cover-corner bl"></span>
    <span class="cover-corner br"></span>
  </div>
  <div class="cover-inner">
    <div class="cover-kicker">The Universe of the</div>
    <h1 class="cover-title">Śrīmad-Bhāgavatam</h1>
    {ORNAMENT_COVER}
    <p class="cover-subtitle">An Illustrated Encyclopedia of Vedic Cosmology</p>
    <p class="cover-meta">Questions &amp; Answers · Details · Curiosities · Texts</p>
    <div class="cover-medallion">
      <img src="{img_uri('cover.jpg')}" alt="Illustration of Bhū-maṇḍala inside the cosmic sphere">
    </div>
    <div class="cover-author">
      <div class="cover-author-main">Based on the original works of Śrīla Prabhupāda</div>
      <div class="cover-author-sub">vedabase.cc · Study Edition</div>
    </div>
  </div>
</section>

<!-- HALF-TITLE & COLOPHON -->
<section class="front-page">
  <div class="half-title">
    <div class="half-title-kicker">Study Encyclopedia</div>
    <h1>The Universe of the<br>Śrīmad-Bhāgavatam</h1>
    {ORNAMENT}
    <p>Fourteen Planes · Two Himalayas · Gravity &amp; Density · Acintya</p>
  </div>
  <div class="colophon">
    <p><strong>Illustrated Encyclopedia Edition (2026)</strong></p>
    <p>All scriptural quotations reproduce verbatim the original editions published during the lifetime of His Divine Grace A. C. Bhaktivedanta Swami Prabhupāda, retrieved from <a href="https://vedabase.cc">vedabase.cc</a> (verified against first-edition scans). Quotations from the July 5, 1977 Vṛndāvana room conversation come from the full transcript at <a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a>.</p>
    <p>The geometric and astronomical diagrams serve as visual study aids. They do not replace careful study of the Fifth Canto of <em>Śrīmad-Bhāgavatam</em> or guidance received in disciplic succession. Typeset in EB Garamond.</p>
  </div>
</section>

<!-- TABLE OF CONTENTS -->
<section class="toc-page">
  <div class="toc-kicker">Contents</div>
  <h1 class="toc-title">Contents</h1>
  <ul class="toc-list">
    <li class="toc-item"><a href="#intro"><span class="toc-num">Intro</span><span class="toc-label">How to Read This Encyclopedia</span></a><span class="toc-sub">The three-layer method and Śukadeva Gosvāmī's warning (SB 5.16.4)</span></li>
    <li class="toc-item"><a href="#e1"><span class="toc-num">Entry 1</span><span class="toc-label">The Fourteen Planes of the Universe</span></a><span class="toc-sub">Vertical hierarchy, bila-svarga, Naraka, distances, and link to Earth</span></li>
    <li class="toc-item"><a href="#e2"><span class="toc-num">Entry 2</span><span class="toc-label">Spherical or Flat? The Three Scales</span></a><span class="toc-sub">Brahmāṇḍa, the Bhū-maṇḍala disc, and our physical Earth (bhū-gola)</span></li>
    <li class="toc-item"><a href="#e3"><span class="toc-num">Entry 3</span><span class="toc-label">Where We Live: Jambūdvīpa and Bhārata-varṣa</span></a><span class="toc-sub">Mount Sumeru, the nine varṣas, and bhoga-bhūmi versus karma-kṣetra</span></li>
    <li class="toc-item"><a href="#e4"><span class="toc-num">Entry 4</span><span class="toc-label">How the Two Himalayas Connect</span></a><span class="toc-sub">Cosmic and physical scales, the Ganges, real rivers, and projection</span></li>
    <li class="toc-item"><a href="#e5"><span class="toc-num">Entry 5</span><span class="toc-label">Ananta Śeṣa, Two Waters, Poles, and Tilt</span></a><span class="toc-sub">Lavaṇodadhi vs. Garbhodaka, six-month polar sun, and the 23.5° angle</span></li>
    <li class="toc-item"><a href="#e6"><span class="toc-num">Entry 6</span><span class="toc-label">Does the Earth Spin or the Sky?</span></a><span class="toc-sub">Kāla-cakra, Āryabhaṭa, reference frames, and slow axial motions</span></li>
    <li class="toc-item"><a href="#e7"><span class="toc-num">Entry 7</span><span class="toc-label">Australia, Gravity, Air, and Density</span></a><span class="toc-sub">Ākarṣaṇa-śakti, tangerines, butterflies, and the density tower</span></li>
    <li class="toc-item"><a href="#e8"><span class="toc-num">Entry 8</span><span class="toc-label">Śrīla Prabhupāda's Position</span></a><span class="toc-sub">Beyond "flat or globe," acintya, and the July 1977 Vṛndāvana talks</span></li>
    <li class="toc-item"><a href="#e9"><span class="toc-num">Entry 9</span><span class="toc-label">Beyond the Cosmic Egg</span></a><span class="toc-sub">The seven coverings, the Causal Ocean, Brahmajyoti, and Goloka Vṛndāvana</span></li>
    <li class="toc-item"><a href="#apendice"><span class="toc-num">Appendix</span><span class="toc-label">Core Glossary &amp; Verified References</span></a><span class="toc-sub">Sixteen Sanskrit terms and twenty linked citations from vedabase.cc</span></li>
  </ul>
</section>

<!-- INTRODUCTION -->
<section class="entry" id="intro">
  <div class="entry-kicker">Introduction · Method</div>
  <h1 class="entry-title">How to Read This Encyclopedia</h1>
  <p class="entry-subtitle">Before drawing a single map, Śrīmad-Bhāgavatam notes the limit of human senses</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16.4 · vedabase.cc</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">What does this book cover?</p>
        <p class="qa-a">It puts in logical order the main questions raised by the Fifth Canto: the fourteen planes, the shape of the universe, how the two Himalayas connect, rotation, the poles, gravity, density, and Śrīla Prabhupāda's stated stance.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">How is each entry structured?</p>
        <p class="qa-a">Direct answers first in <em>Questions &amp; Answers</em>, followed by two-column details with diagrams and tables, <em>Concrete Facts &amp; Curiosities</em>, verbatim quotes in <em>In the Texts</em>, and a three-point summary in <em>What You Take Away</em>.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Two Common Mistakes</h2>
    <p class="first-para"><span class="dc">T</span>he cosmological chapters of the Fifth Canto often trigger two opposite reactions. One side dismisses the numbers as poetic myth. The other side tries to force every number onto a rigid, flat three-dimensional map while denying everyday geography and physics.</p>
    <p>Before naming a single ocean or mountain range, Śukadeva Gosvāmī sets a sober middle ground: no one inside the material world has perfect senses capable of mapping the Lord's energy through speculation alone.</p>
    <h2>Three Layers Kept Separate</h2>
    <p>Every entry separates three sources of information so nothing gets blurred:</p>
    <ul>
      <li><strong>What the verse states:</strong> verbatim original English texts from <em>vedabase.cc</em> and the July 5, 1977 Vṛndāvana transcript.</li>
      <li><strong>What the <em>ācāryas</em> explain:</strong> comments from Śrīla Viśvanātha Cakravartī Ṭhākura and Śrīla Prabhupāda, alongside classical Indian astronomy (<em>Jyotiṣa</em>).</li>
      <li><strong>What physics and astronomy measure:</strong> observations within our sensory range (polar flattening, Foucault's pendulum, buoyancy, free fall).</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>"The great <em>ṛṣi</em> Śukadeva Gosvāmī said: My dear King, there is no limit to the expansion of the Supreme Personality of Godhead's material energy. This material world is a transformation of the material qualities [<em>sattva-guṇa, rajo-guṇa</em> and <em>tamo-guṇa</em>], yet no one could possibly explain it perfectly, even in a lifetime as long as that of Brahmā No one in the material world is perfect, and an imperfect person could not describe this material universe accurately, even after continued speculation. O King, I shall nevertheless try to explain to you the principal regions, such as Bhū-golaka [Bhūloka], with their names, forms, measurements and various symptoms."</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.16.4 · <a href="https://vedabase.cc/sb/5/16/4/">vedabase.cc/sb/5/16/4/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> The Fifth Canto is neither a road atlas nor a demand to ignore daily observation; it maps a hierarchical cosmos aimed at spiritual awakening.</p>
    <p><strong>2.</strong> Keeping verse, <em>ācārya</em> commentary, and physical measurement distinct removes most apparent contradictions.</p>
    <p><strong>3.</strong> Every quote from Śrīla Prabhupāda in this volume is documented and linked to <em>vedabase.cc</em>.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 1 -->
<section class="entry" id="e1">
  <div class="entry-kicker">Cosmology · Entry 1</div>
  <h1 class="entry-title">The Fourteen Planes of the Universe</h1>
  <p class="entry-subtitle">Where we live, what lies above and below, and how those planes relate to visible Earth</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16–26 · vedabase.cc</p>

  <figure class="hero-fig">
    <img src="{img_uri('ch1_fourteen_planes.jpg')}" alt="Artistic cross-section of heavenly planes, central lotus disc, subterranean realms, and cosmic ocean">
    <figcaption>Vertical view: heavenly pavilions, central Bhū-maṇḍala disc, subterranean dwellings, and lower cosmic ocean.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">How does the Bhāgavatam organize the universe?</p>
        <p class="qa-a">As a hierarchy of fourteen planes of existence (<em>lokas</em>) ordered by consciousness, karma, and body type, not merely empty space with isolated rocks.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Are the seven lower planes hell?</p>
        <p class="qa-a">No. They are <em>bila-svarga</em> ("subterranean heavens"), opulent regions lit by jewels. The hellish planets (<em>Naraka</em>) sit below Pātāla.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">How do these planes connect to our Earth?</p>
        <p class="qa-a">Not simply by straight-line travel. Human bodies in <em>Kali-yuga</em> register the physical three-dimensional slice; other planes operate on subtler levels tied to consciousness and karma.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What lies beneath the entire system?</p>
        <p class="qa-a">Beneath Pātāla lie <em>Naraka</em> and, 30,000 <em>yojanas</em> farther down, Ananta Śeṣa resting on the Garbhodaka Ocean, upholding the whole structure.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">The Seven Higher Planes</h2>
    <p class="first-para"><span class="dc">I</span>n Chapters 16 through 26 of the Fifth Canto, the material universe (<em>brahmāṇḍa</em>) stacks fourteen planetary systems from top to bottom: seven upper levels (counting our middle plane) and seven lower levels:</p>
    <ul>
      <li><strong>Satyaloka (Brahmaloka):</strong> abode of Brahmā and liberated souls awaiting transfer to the spiritual world.</li>
      <li><strong>Tapoloka and Janaloka:</strong> homes of sages and yogīs practicing strict austerity (<em>tapas</em>) and celibacy.</li>
      <li><strong>Maharloka:</strong> residence of great sages such as Bhṛgu. Along with the three planes above it, Maharloka survives the night of Brahmā.</li>
      <li><strong>Svarloka (Svarga):</strong> heavenly planets of the demigods (Indra and others), dedicated to long-lasting pious enjoyment.</li>
      <li><strong>Bhuvarloka:</strong> intermediate sky where the sun, moon, stars, and subtle beings (<em>siddhas, cāraṇas, yakṣas</em>) move.</li>
      <li><strong>Bhūrloka (Bhū-maṇḍala):</strong> the middle plane, whose central island holds Bhārata-varṣa.</li>
    </ul>
    <h2>The Seven Lower Planes (bila-svarga)</h2>
    <p>Below Bhū-maṇḍala sit <strong>Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala, and Pātāla</strong>, separated by <strong>10,000 <em>yojanas</em> each</strong> (70,000 <em>yojanas</em> total ≈ 560,000 miles / ~900,000 km). Inhabited by <em>asuras</em> and <em>nāgas</em>, they contain wealthy palaces lit by jewels rather than sunlight.</p>
    <p>Below Pātāla sit the <strong>hellish planets (<em>Naraka</em>, Ch. 26)</strong>, temporary stations for karmic correction. Another <strong>30,000 <em>yojanas</em> (~240,000 miles) below Pātāla</strong> (~100,000 <em>yojanas</em> below Bhū-maṇḍala), Ananta Śeṣa rests on the <strong>Garbhodaka Ocean</strong> (SB 5.25.1).</p>
    <h2>Connection to Visible Earth</h2>
    <p>In the <em>Bhāgavatam</em>'s view, perception tracks sensory capacity and consciousness. Our physical frame in <em>Kali-yuga</em> sees only the three-dimensional slice of Bhārata-varṣa, while heavenly regions, other <em>varṣas</em>, and <em>bila-svargas</em> occupy subtler registers of the same cosmic structure.</p>
  </div>

  <figure class="svg-fig">
    {fig1}
    <figcaption><strong>Figure 1.1.</strong> Vertical schematic of <em>brahmāṇḍa</em> showing the seven upper planes, Bhū-maṇḍala, the seven <em>bila-svargas</em>, Naraka, Ananta Śeṣa, and the Garbhodaka Ocean (heights not drawn to linear scale).</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>Partial dissolution shelter:</strong> during the "night of Brahmā," the lowest three worlds (Bhū, Bhuvar, Svar) submerge, while Maharloka, Janaloka, Tapoloka, and Satyaloka remain untouched.</li>
      <li><strong>Total depth below Bhū-maṇḍala:</strong> combining the seven lower gaps (70,000 <em>yojanas</em>) and the span to Ananta Śeṣa (30,000 <em>yojanas</em>) puts Śeṣa roughly 100,000 <em>yojanas</em> (~800,000 miles) below the middle plane.</li>
      <li><strong>No solar day or night:</strong> in <em>bila-svarga</em>, light comes from jewels set into architecture and on the hoods of the <em>nāgas</em>.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>"My dear King, beneath this earth are seven other planets, known as Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala and Pātāla. I have already explained the situation of the planetary systems of earth. The width and length of the seven lower planetary systems are calculated to be exactly the same as those of earth."</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.24.7 · <a href="https://vedabase.cc/sb/5/24/7/">vedabase.cc/sb/5/24/7/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> The <em>Bhāgavatam</em> orders the universe into fourteen planes ranked by consciousness, karma, and body type.</p>
    <p><strong>2.</strong> The seven lower worlds (<em>bila-svarga</em>) are not hell; <em>Naraka</em> lies beneath Pātāla, and Ananta Śeṣa sits 30,000 <em>yojanas</em> lower still.</p>
    <p><strong>3.</strong> Human senses in <em>Kali-yuga</em> access only our physical slice; entering other planes requires a different qualification.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 2 -->
<section class="entry" id="e2">
  <div class="entry-kicker">Cosmic Geometry · Entry 2</div>
  <h1 class="entry-title">Spherical or Flat? The Three Scales</h1>
  <p class="entry-subtitle">Why Brahmāṇḍa, Bhū-maṇḍala, and bhū-gola name three objects of very different size</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16.1, 5.16.5, 5.20.2, 5.20.35, 5.20.38 · Sūrya-siddhānta Ch. 12</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Is Bhū-maṇḍala round, spherical, or flat?</p>
        <p class="qa-a">Round and flat: a circular horizontal disc (not a sphere) bisecting the spherical interior of the universe.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Does that contradict our spherical Earth?</p>
        <p class="qa-a">No. <em>Bhū-maṇḍala</em> spans roughly four billion miles (the scale of the planetary orbital plane). Our physical Earth is <em>bhū-gola</em>, a globe inside Bhārata-varṣa.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What is the exact shape of bhū-gola?</p>
        <p class="qa-a">Nearly a perfect sphere, slightly flattened at the poles (oblate spheroid): equatorial radius ~6,378 km vs. polar ~6,357 km (21 km difference = 0.33%).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why are two widths given for Jambūdvīpa?</p>
        <p class="qa-a">SB 5.16.5 states "one million yojanas," while SB 5.20.2 gives 100,000 <em>yojanas</em> (<em>eka-lakṣa</em>), the standard Purāṇic figure matching the cumulative distance to Lokāloka.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig compact">
    {fig2}
    <figcaption><strong>Figure 2.1.</strong> Three distinct scales: (A) the spherical universe (<em>brahmāṇḍa</em>), (B) the flat horizontal disc of Bhū-maṇḍala, and (C) our spherical Earth (<em>bhū-gola</em>) within Bhārata-varṣa.</figcaption>
  </figure>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">1. Brahmāṇḍa: The Spherical Egg</h2>
    <p class="first-para"><span class="dc">M</span>uch modern confusion comes from applying the word "earth" to three separate scales. The largest is <em>brahmāṇḍa</em>, literally "egg of Brahmā": a hollow sphere <strong>500 million <em>yojanas</em></strong> across (~4 billion miles at 1 <em>yojana</em> ≈ 8 miles in Śrīla Prabhupāda's books).</p>
    <h2>2. Bhū-maṇḍala: The Horizontal Disc</h2>
    <p>In Sanskrit, <em>maṇḍala</em> means circle, ring, or disc. Bhū-maṇḍala forms a lotus-shaped horizontal plane across the middle of the cosmic sphere. In SB 5.16.5, its central island, Jambūdvīpa, is described as <em>samavartulo yathā puṣkara-patram</em> ("round like the leaf of a lotus flower").</p>
    <p>Seven concentric islands (<em>dvīpas</em>) alternate with <strong>seven oceans</strong>: salt water, sugarcane juice, liquor, <em>ghee</em>, milk, yogurt, and sweet water. Beyond the last ocean stretches a mirror-like golden land (SB 5.20.35), ringed by Mount <strong>Lokāloka</strong> at <strong>125 million <em>yojanas</em></strong> from Sumeru (SB 5.20.38), marking the edge of sunlight.</p>
    <h2>3. Bhū-gola: Our Physical Planet</h2>
    <p>Unlike <em>maṇḍala</em> (disc), <strong><em>gola</em> means sphere or globe</strong>. SB 5.20.38 uses <em>bhū-gola</em> at cosmic scale for the sphere linked to Bhū-maṇḍala; classical Vedic astronomy (<em>Sūrya-siddhānta</em>, Ch. 12, <em>Bhūgolādhyāya</em>) applies it directly to <strong>our Earth</strong> suspended in space.</p>
    <p>Centrifugal flattening of only <strong>0.33%</strong> leaves a 42 km gap between equatorial and polar diameters on a ~12,742 km sphere, invisible to the unaided eye from orbit.</p>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 24%">Term</th>
        <th style="width: 19%">Shape</th>
        <th style="width: 25%">Approximate Scale</th>
        <th style="width: 32%">What It Denotes</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Brahmāṇḍa</strong></td>
        <td>Sphere</td>
        <td>Ø 500M <em>yojanas</em></td>
        <td>Entire interior of the material universe.</td>
      </tr>
      <tr>
        <td><strong>Bhū-maṇḍala</strong></td>
        <td>Flat disc</td>
        <td>~4 billion miles</td>
        <td>Middle planetary plane (comparable to the ecliptic).</td>
      </tr>
      <tr>
        <td><strong>Bhū-gola (Earth)</strong></td>
        <td>Oblate spheroid</td>
        <td>Ø ~12,742 km (0.33%)</td>
        <td>The physical planet we walk on, inside Bhārata-varṣa.</td>
      </tr>
    </tbody>
  </table>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>The clearance gap (Viśvanātha Cakravartī Ṭhākura, SB 5.20.38):</strong> in his Sanskrit commentary (full verse quoted in Entry 8), he calculates that Bhū-maṇḍala spans slightly less than 500 million <em>yojanas</em>, leaving a <strong>17-<em>lakh</em> (1.7 million <em>yojana</em>)</strong> gap on every side inside the universal shell. That makes it conceivable for Ananta Śeṣa to hold the disc and Varāhadeva to lift it after submersion.</li>
      <li><strong>Modern figure in SB 5.16.1:</strong> Śrīla Prabhupāda cites the Earth-Sun distance (93 million miles / 150 million km) as a practical reference for the radius of sunlight across Bhū-maṇḍala.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"The planetary system known as Bhū-maṇḍala resembles a lotus flower, and its seven islands resemble the whorl of that flower. The length and breadth of the island known as Jambūdvīpa, which is situated in the middle of the whorl, are one million yojanas [eight million miles]. Jambūdvīpa is round like the leaf of a lotus flower."</p>
        <p class="cite">SB 5.16.5 · <a href="https://vedabase.cc/sb/5/16/5/">vedabase.cc/sb/5/16/5/</a></p>
      </div>
      <div class="text-quote">
        <p>"As Sumeru Mountain is surrounded by Jambūdvīpa, Jambūdvīpa is also surrounded by an ocean of salt water. The breadth of Jambūdvīpa is 100,000 yojanas [800,000 miles], and the breadth of the saltwater ocean is the same. As a moat around a fort is sometimes surrounded by gardenlike forest, the saltwater ocean surrounding Jambūdvīpa is itself surrounded by Plakṣadvīpa. The breadth of Plakṣadvīpa is twice that of the saltwater ocean—in other words 200,000 yojanas [1,600,000 miles]."</p>
        <p class="cite">SB 5.20.2 · <a href="https://vedabase.cc/sb/5/20/2/">vedabase.cc/sb/5/20/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> Spherical universe (<em>brahmāṇḍa</em>) → flat circular disc (<em>Bhū-maṇḍala</em>) → spherical planet (<em>bhū-gola</em>) inside Bhārata-varṣa.</p>
    <p><strong>2.</strong> <em>Maṇḍala</em> means disc and <em>gola</em> means sphere; mixing the scales creates the false clash between "flat" and "round."</p>
    <p><strong>3.</strong> Viśvanātha Cakravartī Ṭhākura shows mathematically how the disc fits inside the cosmic egg with room at its edges.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 3 -->
<section class="entry" id="e3">
  <div class="entry-kicker">Sacred Geography · Entry 3</div>
  <h1 class="entry-title">Where We Live: Jambūdvīpa and Bhārata-varṣa</h1>
  <p class="entry-subtitle">Nine regions of the central island and why even the demigods pray for birth here</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.4.9, 5.16.7, 5.19.20–21</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Where is our region inside Bhū-maṇḍala?</p>
        <p class="qa-a">In <strong>Bhārata-varṣa</strong>, the southernmost division of Jambūdvīpa (the central island), lying south of the Himālaya range.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What are the other eight varṣas like?</p>
        <p class="qa-a">"Earthly heavens" (<em>bhauma-svarga</em> or <em>bhoga-bhūmi</em>): lifespans of thousands of years, steady health, and enjoyment of past pious merit.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why is Bhārata-varṣa unique?</p>
        <p class="qa-a">It is the only <em>karma-kṣetra</em> (field of action): life is brief and mixes comfort with hardship, spurring <em>bhakti-yoga</em> and release from <em>saṁsāra</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why does Bhārata-varṣa mean India today?</p>
        <p class="qa-a">In SB 5.4.9, Śrīla Prabhupāda notes the name once covered the whole planet; historically it narrowed to the peninsula from the Himalayas to Cape Comorin.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig">
    {fig3}
    <figcaption><strong>Figure 3.1.</strong> Overhead map of Jambūdvīpa showing its nine <em>varṣas</em>, six east-west mountain ranges, Mālyavān (west), Gandhamādana (east), and central Mount Sumeru.</figcaption>
  </figure>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Sumeru and the Nine Regions</h2>
    <p class="first-para"><span class="dc">A</span>t the exact center of Jambūdvīpa stands golden Mount <strong>Sumeru</strong> in <em>Ilāvṛta-varṣa</em>. Shaped like an inverted lotus pericarp (wider at the top than the base), it reaches <strong>100,000 <em>yojanas</em></strong> in total height: 16,000 beneath the earth and 84,000 above (SB 5.16.7).</p>
    <p>Six east-west mountain ranges and two north-south ranges (Mālyavān to the west, Gandhamādana to the east) divide Jambūdvīpa into <strong>nine <em>varṣas</em></strong>: Ilāvṛta, Kuru, Hiraṇmaya, Ramyaka, Ketumāla, Bhadrāśva, Hari-varṣa, Kimpuruṣa-varṣa, and Bhārata-varṣa.</p>
    <h2>Bhoga-bhūmi versus Karma-kṣetra</h2>
    <p>The other eight <em>varṣas</em> and surrounding islands serve as <em>bhoga-bhūmi</em> (lands of enjoyment). Residents spend past pious credits there without creating much new karma or feeling urgency to escape rebirth.</p>
    <p>Only in <strong>Bhārata-varṣa</strong> (<em>karma-kṣetra</em>) does human life pair brevity with joy and pain. Right before the demigods' song (SB 5.19.20), the <em>Bhāgavatam</em> names the cure for ignorance: associating with pure devotees and serving Lord Vāsudeva.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>A massive underground root:</strong> of Sumeru's 100,000 <em>yojanas</em> (800,000 miles), SB 5.16.7 places <strong>16,000 <em>yojanas</em> (128,000 miles)</strong> beneath the earth and 84,000 (672,000 miles) above.</li>
      <li><strong>Origin of the name Bhārata:</strong> the planet took its name from the saintly king Bharata, eldest of Ṛṣabhadeva's hundred sons (SB 5.4.9).</li>
      <li><strong>Caitanya Mahāprabhu's charge:</strong> in the same purport (SB 5.4.9), Śrīla Prabhupāda quotes <em>Cc. Ādi 9.41</em> urging those born here to make life successful and work for everyone's benefit.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"Amidst these divisions, or varṣas, is the varṣa named Ilāvṛta, which is situated in the middle of the whorl of the lotus. Within Ilāvṛta-varṣa is Sumeru Mountain, which is made of gold. Sumeru Mountain is like the pericarp of the lotuslike Bhū-maṇḍala planetary system. The mountain's height is the same as the width of Jambūdvīpa—or, in other words, 100,000 yojanas [800,000 miles]. Of that, 16,000 yojanas [128,000 miles] are within the earth, and therefore the mountain's height above the earth is 84,000 yojanas [672,000 miles]."</p>
        <p class="cite">SB 5.16.7 · <a href="https://vedabase.cc/sb/5/16/7/">vedabase.cc/sb/5/16/7/</a></p>
      </div>
      <div class="text-quote">
        <p>"Since the human form of life is the sublime position for spiritual realization, all the demigods in heaven speak in this way: How wonderful it is for these human beings to have been born in the land of Bhārata-varṣa. They must have executed pious acts of austerity in the past, or the Supreme Personality of Godhead Himself must have been pleased with them. Otherwise, how could they engage in devotional service in so many ways? We demigods can only aspire to achieve human births in Bhārata-varṣa to execute devotional service, but these human beings are already engaged there."</p>
        <p class="cite">SB 5.19.21 · <a href="https://vedabase.cc/sb/5/19/21/">vedabase.cc/sb/5/19/21/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> We live in Bhārata-varṣa at the southern tip of Jambūdvīpa, apart from the static luxury of the other eight <em>varṣas</em>.</p>
    <p><strong>2.</strong> Short life and mixed experience make <em>bhakti-yoga</em> possible here, drawing the admiration of the demigods.</p>
    <p><strong>3.</strong> Bhārata-varṣa once named the whole planet; the spiritual call applies to every human being today.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 4 -->
<section class="entry" id="e4">
  <div class="entry-kicker">Scales · Entry 4</div>
  <h1 class="entry-title">How the Two Himalayas Connect</h1>
  <p class="entry-subtitle">The 10,000-yojana cosmic Himālaya and the mountains on India's northern border</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.4.9, 5.16.9–10, 5.17.9, 5.19.16–18 · 770705dcvrn</p>

  <figure class="hero-fig compact">
    <img src="{img_uri('ch3_himalayas.jpg')}" alt="Snow-capped Himalayan peaks beneath constellations with a sacred river descending into the valley">
    <figcaption>The physical Himalayas: visible threshold of Bhārata-varṣa and descent point of sacred waters.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Are they two unrelated places or the same?</p>
        <p class="qa-a">Not unrelated: they represent two scales (one cosmic/subtle, one terrestrial/visible) of the same sacred geographical border.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">How does the Bhāgavatam itself link them?</p>
        <p class="qa-a">Through three bridges: the Ganges (<em>Alakanandā</em>) flowing to Gaṅgā-sāgara and Prayāga, real Indian rivers and peaks (SB 5.19.16–18), and the modern definition in SB 5.4.9.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why do we measure 8.85 km instead of 80,000 miles?</p>
        <p class="qa-a">Two complementary keys: limited three-dimensional perception in <em>Kali-yuga</em> (SB 5.16.10) and fractal scale projection in Purāṇic mapping.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Can human instruments verify the cosmic height?</p>
        <p class="qa-a">Śrīla Prabhupāda states in SB 5.16.10 that experimental knowledge can neither verify nor disprove Śukadeva Gosvāmī's measurements.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">The Scale Contrast</h2>
    <p class="first-para"><span class="dc">I</span>n SB 5.16.9, three east-west ranges stand south of Ilāvṛta-varṣa: <strong>Niṣadha, Hemakūṭa, and Himālaya</strong>. Each stands <strong>10,000 <em>yojanas</em></strong> (~80,000 miles / ~129,000 km high, roughly ten times Earth's diameter) and marks off Hari-varṣa, Kimpuruṣa-varṣa, and Bhārata-varṣa.</p>
    <p>By contrast, the physical Himalayas along India's northern frontier stretch roughly <strong>2,400 km long</strong> and peak at <strong>8.85 km</strong> (Everest).</p>
    <h2>Three Direct Textual Bridges</h2>
    <p>The <em>Bhāgavatam</em> itself ties the cosmic Himālaya directly to familiar Indian geography:</p>
    <ul>
      <li><strong>Course of the Ganges (SB 5.17.9):</strong> the <em>Alakanandā</em> branch descends from Brahmapurī (near Meru), drops over Hemakūṭa and Himakūṭa (Himālaya), crosses Bhārata-varṣa, and enters the southern salt ocean. Śrīla Prabhupāda identifies the delta with <strong>Gaṅgā-sāgara</strong> (Bay of Bengal) and names <strong>Prayāga</strong> where it meets the Yamunā.</li>
      <li><strong>Real mountains and rivers (SB 5.19.16–18):</strong> inside the same Bhārata-varṣa appear <strong>Govardhana, Vindhya, Sahya, Citrakūṭa, Veṅkaṭa, Mahendra</strong> and rivers such as <strong>Yamunā, Godāvarī, Narmadā, Kāverī, Sarayū, Sarasvatī, Brahmaputra, and Sindhu</strong>.</li>
      <li><strong>Historical narrowing (SB 5.4.9, purport):</strong> <em>"At the present moment Bhārata-bhūmi, or Bhārata-varṣa, is a small piece of land extending from the Himalaya Mountains to Cape Comorin."</em></li>
    </ul>
    <h2>Two Keys to the Connection</h2>
    <h3>1. Multidimensional Perception (Śrīla Prabhupāda)</h3>
    <p>In SB 5.16.10, Śrīla Prabhupāda emphasizes that Bhū-maṇḍala includes regions (Kimpuruṣa, Hari-varṣa, Ilāvṛta-varṣa) inhabited by beings with longer lifespans and semidivine senses. Our current senses record only the local physical strip of Bhārata-varṣa; the 10,000-<em>yojana</em> dimensions belong to the complete plane outside ordinary measurement.</p>
    <h3>2. Scale Projection (Purāṇic Cosmology)</h3>
    <p>Researchers of Fifth Canto cosmology (such as Sadāpūta dāsa / Richard L. Thompson) point out that Purāṇic maps project across nested scales. On that reading, the northern Indian Himalayas (home to <strong>Badarikāśrama, Gaṅgotrī, and Kailāsa</strong>) serve as the local physical counterpart and visible threshold of the cosmic border separating humanity from the northern heavenly <em>varṣas</em>.</p>
  </div>

  <figure class="svg-fig compact">
    {fig4}
    <figcaption><strong>Figure 4.1.</strong> Link between the cosmic Himālaya of Jambūdvīpa (top) and the physical Himalayas of India (bottom), connected by the Alakanandā branch of the Ganges flowing to Gaṅgā-sāgara.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>Aviation remark in 1977 (770705dcvrn):</strong> on July 5, 1977 in Vṛndāvana, Śrīla Prabhupāda noted that commercial planes cruising at 30,000–40,000 feet still avoid flying straight across the highest Himalayan barriers because of hazards and accidents.</li>
      <li><strong>Exact 1-to-10 ratio:</strong> the cosmic Himālaya stands 10,000 <em>yojanas</em> tall, exactly one tenth the 100,000-<em>yojana</em> height of central Mount Sumeru.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"Similarly, south of Ilāvṛta-varṣa and extending from east to west are three great mountains named (from north to south) Niṣadha, Hemakūṭa and Himālaya. Each of them is 10,000 yojanas [80,000 miles] high. They mark the boundaries of the three varṣas named Hari-varṣa, Kimpuruṣa-varṣa and Bhārata-varṣa [India]."</p>
        <p class="cite">SB 5.16.9 · <a href="https://vedabase.cc/sb/5/16/9/">vedabase.cc/sb/5/16/9/</a></p>
      </div>
      <div class="text-quote">
        <p>"The measurements given herein, such as 10,000 <em>yojanas</em> or 100,000 <em>yojanas,</em> should be considered correct because they have been given by Śukadeva Gosvāmī. Our experimental knowledge can neither verify nor disprove the statements of <em>Śrīmad-Bhāgavatam.</em> We should simply hear these statements from the authorities."</p>
        <p class="cite">SB 5.16.10, purport · <a href="https://vedabase.cc/sb/5/16/10/">vedabase.cc/sb/5/16/10/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> The text itself ties the cosmic Himālaya to India through the Ganges (<em>Alakanandā</em> to Gaṅgā-sāgara), real peaks and rivers (SB 5.19.16–18), and SB 5.4.9.</p>
    <p><strong>2.</strong> The size gap (80,000 miles vs. 8.85 km) reflects multidimensional perception limits in <em>Kali-yuga</em> and nested map projection.</p>
    <p><strong>3.</strong> The physical Himalayas are the visible terrestrial counterpart and sacred threshold of the Fifth Canto border range.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 5 -->
<section class="entry" id="e5">
  <div class="entry-kicker">Waters, Poles &amp; Tilt · Entry 5</div>
  <h1 class="entry-title">Ananta Śeṣa, Two Waters, Poles, and Tilt</h1>
  <p class="entry-subtitle">Which ocean rings Jambūdvīpa, how Śeṣa holds the cosmos, and why poles get six months of sun</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.20.2, 5.21.4, 5.21.8–9, 5.24.7, 5.25.1–2 · Sūrya-siddhānta</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Does Earth float near the cosmic ocean?</p>
        <p class="qa-a">It floats in space by the Lord's energy (BG 15.13), yet two separate waters exist: the saltwater ocean <em>Lavaṇodadhi</em> on Bhū-maṇḍala's plane and the Garbhodaka Ocean 100,000 <em>yojanas</em> below.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Does Ananta Śeṣa hold Bhū-maṇḍala directly or does it float above Him?</p>
        <p class="qa-a">Both, because His support is energetic (<em>Saṅkarṣaṇa</em>), not a mechanical table: SB 5.25.1 puts Him 30,000 <em>yojanas</em> below Pātāla, while SB 5.25.2 says all rests on one hood.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Do the poles lack sunlight because Earth is still?</p>
        <p class="qa-a">No. Both poles receive six continuous months of sunlight followed by six months of night. The cause is the relative ~23.5° tilt.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Is bhū-gola tilted?</p>
        <p class="qa-a">The angle between equator and the sun's annual path is always ~23.5°. Hold Earth upright and the sun tilts; hold the ecliptic flat and Earth tilts.</p>
      </div>
    </div>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 24%">Ocean</th>
        <th style="width: 38%">Location in the Fifth Canto</th>
        <th style="width: 38%">Cosmic Role</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Lavaṇodadhi</strong><br>(salt water)</td>
        <td>On the plane of Bhū-maṇḍala, surrounding Jambūdvīpa (SB 5.20.2).</td>
        <td>First of seven concentric oceans dividing the islands of the middle disc.</td>
      </tr>
      <tr>
        <td><strong>Garbhodaka Ocean</strong></td>
        <td>At the base of the universe, below Naraka and Ananta Śeṣa (30,000 <em>yojanas</em> below Pātāla, SB 5.25.1).</td>
        <td>Cosmic waters supporting Garbhodakaśāyī Viṣṇu, from which Varāhadeva lifted the Earth.</td>
      </tr>
    </tbody>
  </table>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Distances Beneath Bhū-maṇḍala</h2>
    <p class="first-para"><span class="dc">R</span>eaders often merge <em>Lavaṇodadhi</em> (surrounding Jambūdvīpa on the middle plane) with the <strong>Garbhodaka Ocean</strong> (filling the lower half of the egg). Between Bhū-maṇḍala and Pātāla sit seven lower worlds spaced 10,000 <em>yojanas</em> apart (70,000 <em>yojanas</em> ≈ 560,000 miles, SB 5.24.7), and <strong>30,000 <em>yojanas</em> (~240,000 miles) below Pātāla</strong> lies Ananta Śeṣa on Garbhodaka (SB 5.25.1).</p>
    <p>Ananta Śeṣa does not act as a stone pillar beneath a roof. As <em>Saṅkarṣaṇa</em> ("the one who draws and holds everything together"), His potency directly sustains both the lower worlds and Bhū-maṇḍala above them.</p>
    <h2>Why the Poles Stay Frozen</h2>
    <p>Both the North and South Poles receive <strong>six unbroken months of sun</strong> followed by <strong>six months of dark</strong>. They stay cold because during polar summer the sun circles low along the horizon, spreading weak slanted heat per square meter.</p>
    <p>This tracks the annual swing between north (<em>uttarāyaṇa</em>, December–June) and south (<em>dakṣiṇāyana</em>, June–December) in SB 5.21.4. Describing Mount Meru, SB 5.21.8–9 notes the light symmetry: where sunrise occurs, sunset faces it directly opposite; midday matches midnight across the circle.</p>
    <h2>Two Ways to Draw 23.5°</h2>
    <p>The <em>Bhāgavatam</em> and <em>Sūrya-siddhānta</em> set the Meru–Dhruvaloka axis vertical and tilt the solar path (24° in classical tables). Modern astronomy sets the ecliptic flat and tilts Earth's axis <strong>23.44°</strong>. Both depict the exact same relative angle.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>A day of the demigods:</strong> in Purāṇic tradition and the <em>Sūrya-siddhānta</em>, the six months of continuous light and six months of darkness at the North Pole (Meru axis) equal one day and one night for the demigods.</li>
      <li><strong>A white mustard seed:</strong> SB 5.25.2 writes <em>ekasminn eva śīrṣaṇi dhriyamāṇam</em>: the entire <em>kṣiti-maṇḍalam</em> resting on just one of Ananta Śeṣa's thousands of hoods like a tiny mustard seed.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"When the sun passes through Meṣa [Aries] and Tulā [Libra], the durations of day and night are equal. When it passes through the five signs headed by Vṛṣabha [Taurus], the duration of the days increases [until Cancer], and then it gradually decreases by half an hour each month, until day and night again become equal [in Libra]."</p>
        <p class="cite">SB 5.21.4 · <a href="https://vedabase.cc/sb/5/21/4/">vedabase.cc/sb/5/21/4/</a></p>
      </div>
      <div class="text-quote">
        <p>"Śrī Śukadeva Gosvāmī continued: This great universe, situated on one of Lord Anantadeva's thousands of hoods, appears just like a white mustard seed. It is infinitesimal compared to the hood of Lord Ananta."</p>
        <p class="cite">SB 5.25.2 · <a href="https://vedabase.cc/sb/5/25/2/">vedabase.cc/sb/5/25/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> Keep <em>Lavaṇodadhi</em> (middle plane) distinct from the Garbhodaka Ocean (100,000 <em>yojanas</em> down beside Ananta Śeṣa).</p>
    <p><strong>2.</strong> Ananta Śeṣa holds the entire system through His energy (<em>Saṅkarṣaṇa</em>), not as a mechanical prop.</p>
    <p><strong>3.</strong> Six-month polar days and nights stem from the ~23.5° relative tilt, not from a motionless Earth missing sunlight.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 6 -->
<section class="entry" id="e6">
  <div class="entry-kicker">Astronomy · Entry 6</div>
  <h1 class="entry-title">Does the Earth Spin or the Sky?</h1>
  <p class="entry-subtitle">Kāla-cakra, Dhruvaloka, reference frames, and slow compatible axial motions</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.21.12, 5.22.2, 5.23.2–3 · Āryabhaṭīya · Sūrya-siddhānta</p>

  <figure class="hero-fig">
    <img src="{img_uri('ch5_chariot_sky.jpg')}" alt="Celestial armillary rings turning around a central polestar above mountain silhouettes">
    <figcaption>Kāla-cakra, the wheel of time: heavenly rings turning around Dhruvaloka, the fixed polestar.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Does Earth spin at 1,670 km/h in the Bhāgavatam?</p>
        <p class="qa-a">No. In the Fifth Canto, Bhū-maṇḍala stays fixed while the luminaries circle Dhruvaloka under <em>kāla</em> and cosmic wind (<em>vāyu</em>).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Can both sky and Earth spin every 24 hours?</p>
        <p class="qa-a">Not as two independent 24-hour turns: they would double up (12-hour days) or cancel out (permanent daylight on one side, permanent night on the other).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Could Earth have a very slight slow motion?</p>
        <p class="qa-a">Yes. Very slow motions coexist cleanly with the daily cycle, including the ~25,772-year precession also tracked in <em>Jyotiṣa</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why does physics assign daily rotation to Earth?</p>
        <p class="qa-a">Surface instruments measure 15°/hour without looking at the sky: Foucault's pendulum, ring-laser gyroscopes, and the Coriolis effect.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Speeds in Both Models</h2>
    <p class="first-para"><span class="dc">M</span>odern physics assigns Earth an equatorial spin of <strong>~1,670 km/h</strong> (one turn every 23 h 56 min) and a solar orbit above 107,000 km/h. The Fifth Canto fixes Bhū-maṇḍala and assigns speed to the sun's chariot atop Mānasottara: <strong>3,400,800 <em>yojanas</em></strong> (~27.2 million miles / ~43.8 million km) per 48-minute <em>muhūrta</em> (SB 5.21.12).</p>
    <p>To illustrate daily rotation combined with annual drift through the zodiac, Śukadeva Gosvāmī offers two images: ants walking atop a spinning potter's wheel (SB 5.22.2) and bulls tethered around a central threshing post (SB 5.23.3).</p>
    <h2>Two Streams in Classical Jyotiṣa</h2>
    <ul>
      <li><strong>Majority view (<em>Sūrya-siddhānta</em>, Bhāskarācārya):</strong> keeps the spherical Earth still and moves the stars and sun via cosmic wind (<em>pravaha-vāyu</em>), matching the <em>Bhāgavatam</em>.</li>
      <li><strong>Āryabhaṭa (5th c. CE, <em>Āryabhaṭīya</em>):</strong> proposed that the spherical Earth spins daily, comparing it to a rider in a moving boat watching fixed shore trees sweep backward.</li>
    </ul>
    <h2>Reference Frames and Slow Motions</h2>
    <p>A geocentric frame (fixed ground, turning sky) and an inertial frame (turning Earth) describe the exact same 15°/hour relative rotation from two vantage points. Local tests (Foucault, laser gyros, Coriolis) lead modern physics to prefer the inertial frame.</p>
    <p>Alongside that daily cycle, three tiny or slow motions operate:</p>
    <ul>
      <li><strong>Precession (<em>ayana-calana</em>):</strong> slow axial wobble taking ~<strong>25,772 years</strong> (~50″/year; ~1° in a human lifetime), producing the <em>ayanāṁśa</em> gap between sidereal Vedic and tropical zodiacs.</li>
      <li><strong>Nutation and Chandler wobble:</strong> small oscillations of a few arcseconds or meters across the surface.</li>
      <li><strong>Continental drift:</strong> tectonic shifts of a few centimeters each year.</li>
    </ul>
  </div>

  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Figure 5.1.</strong> Two reference frames for the same daily relative spin and the same ~23.5° angle between equator and solar path.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>Over a thousand years before Copernicus:</strong> Āryabhaṭa described daily rotation of a spherical Earth in the 5th century CE using the river-boat analogy.</li>
      <li><strong>No stars needed:</strong> hurricanes spiral opposite ways in the northern and southern hemispheres due to the Coriolis effect, registering 15°/hour right on the surface.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>"Established by the supreme will of the Supreme Personality of Godhead, the polestar, which is the planet of Mahārāja Dhruva, constantly shines as the central pivot for all the stars and planets. The unsleeping, invisible, most powerful time factor causes these luminaries to revolve around the polestar without cessation."</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.23.2 · <a href="https://vedabase.cc/sb/5/23/2/">vedabase.cc/sb/5/23/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> Two 24-hour turns cannot add up; the <em>Bhāgavatam</em> and modern astronomy choose different frames for one relative spin.</p>
    <p><strong>2.</strong> A very slow Earth motion coexists smoothly: the ~25,772-year precession (<em>ayana-calana</em>).</p>
    <p><strong>3.</strong> Foucault's pendulum, laser gyroscopes, and Coriolis winds supply the local evidence for Earth's 15°/hour spin.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 7 -->
<section class="entry" id="e7">
  <div class="entry-kicker">Physics &amp; Śāstra · Entry 7</div>
  <h1 class="entry-title">Australia, Gravity, Air, and Density</h1>
  <p class="entry-subtitle">Why people in the south do not fall off, what ākarṣaṇa-śakti means, and where "density alone" fails</p>
  <p class="entry-meta">Bhagavad-gītā 15.13 · Śrīmad-Bhāgavatam 5.23.3 · Siddhānta-śiromaṇi (12th c.)</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Without a "law of gravity," why don't Australians fall off?</p>
        <p class="qa-a">On a sphere surrounded by space there is no cosmic "down." "Down" always points toward Earth's center through attraction Bhāskarācārya called <em>ākarṣaṇa-śakti</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Does Śrīla Prabhupāda deny that stones fall down?</p>
        <p class="qa-a">No. SB 5.23.3 rejects attributing cosmic order to a blind impersonal law without God, not the everyday fact that a dropped stone hits the ground in Sydney.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Is "density alone" the same as ākarṣaṇa-śakti?</p>
        <p class="qa-a">No, it is the opposite. <em>Ākarṣaṇa</em> means "attraction" toward the center (the classical term for gravity), not buoyancy by density.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Do tangerines, butterflies, or layered jars refute gravity?</p>
        <p class="qa-a">No. Density (g/cm³) has no direction: without a downward pull, neither a tangerine nor a density tower knows where the bottom is.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig compact">
    {fig6}
    <figcaption><strong>Figure 6.1.</strong> On a sphere surrounded by space, "down" always points toward Earth's center (<em>ākarṣaṇa-śakti</em>) and "up" points toward the open sky.</figcaption>
  </figure>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Australia and Bhāskarācārya</h2>
    <p class="first-para"><span class="dc">C</span>enturies before Newton, Vedic astronomers (<em>Sūrya-siddhānta</em> and Bhāskarācārya's 12th-century <em>Siddhānta-śiromaṇi</em>) answered how people stand on the opposite side of the globe (<em>bhū-gola</em>): Earth carries <strong><em>ākarṣaṇa-śakti</em></strong> ("power of attraction," sharing the Sanskrit root of <em>Saṅkarṣaṇa</em> and <em>Kṛṣṇa</em>) toward its center. Residents of Australia feel the ground underfoot and sky overhead.</p>
    <h2>Blind Law versus Personal Energy</h2>
    <p>When criticizing "the laws of gravity" in SB 5.23.3, Śrīla Prabhupāda targets impersonal materialism. Neither the <em>Bhāgavatam</em> nor the <em>Gītā</em> (BG 15.13) teaches "density alone": planets remain suspended by Kṛṣṇa's personal energy working through air (<em>vāyu</em>), time (<em>kāla</em>), and karma, much like water-laden clouds or soaring <em>śyena</em> eagles.</p>
    <h2>Tangerines and Butterflies</h2>
    <ul>
      <li><strong>Tangerine in water:</strong> unpeeled it floats because porous skin traps air, lowering average density below water; peeled it sinks. Without a prior downward pull, Archimedes' principle cannot act because density carries no direction.</li>
      <li><strong>Butterflies:</strong> pull scales with each object's mass. On an ocean of trillions of tons the total pull is immense; on a half-gram butterfly it equals half a gram. Its wings overcome that easily by pushing air (the same aerodynamic principle cited in SB 5.23.3).</li>
    </ul>
    <h2>The Layered Jar (Density Tower)</h2>
    <p>Stacking honey, dish soap, water, oil, and alcohol with a screw, grape, plastic cap, and cork raises one simple question: <strong>why does honey go to the bottom rather than sideways against the glass?</strong> Under downward pull, 1 cm³ of honey weighs more than 1 cm³ of oil, pushing oil upward.</p>
    <p>Two tests confirm this directly: in a <strong>horizontal centrifuge</strong>, honey migrates <strong>outward toward the rim</strong>; in <strong>free fall</strong> (parabolic flight or orbit), liquids keep their exact density yet <strong>stop layering vertically</strong> and float as spheres.</p>
  </div>

  <figure class="svg-fig compact">
    {fig7}
    <figcaption><strong>Figure 7.1.</strong> The same density tower under three conditions: (1) downward pull, (2) horizontal centrifuge, and (3) free fall with zero net vertical pull.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>Living versus dead body (BG 15.13, purport):</strong> Śrīla Prabhupāda notes that a living person can float in water while the soul remains present, whereas a dead body sinks at once (until decay produces gas).</li>
      <li><strong>Modern airplanes in SB 5.23.3:</strong> in the same purport on air holding up planets, Śrīla Prabhupāda points to Boeing aircraft staying aloft at high altitude through controlled air currents.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"I enter into each planet, and by My energy they stay in orbit. I become the moon and thereby supply the juice of life to all vegetables."</p>
        <p class="cite">Bhagavad-gītā As It Is 15.13 (1972) · <a href="https://vedabase.cc/bg/15/13/">vedabase.cc/bg/15/13/</a></p>
      </div>
      <div class="text-quote">
        <p>"The question of how the planets and stars are floating is also answered in this verse. It is not because of the laws of gravity. Rather, the planets and stars are enabled to float by manipulations of the air. It is due to such manipulations that big, heavy clouds float and big eagles fly in the sky."</p>
        <p class="cite">SB 5.23.3, purport · <a href="https://vedabase.cc/sb/5/23/3/">vedabase.cc/sb/5/23/3/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> Density sets the order in line; attraction (gravity or <em>ākarṣaṇa-śakti</em>) sets which way the line points.</p>
    <p><strong>2.</strong> Nobody stands upside down in Australia because on a sphere "down" always aims toward the center.</p>
    <p><strong>3.</strong> The <em>Bhāgavatam</em> does not replace gravity with "density alone"; it places Kṛṣṇa's personal energy behind all attraction and support.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 8 -->
<section class="entry" id="e8">
  <div class="entry-kicker">Method &amp; Authority · Entry 8</div>
  <h1 class="entry-title">Śrīla Prabhupāda's Position</h1>
  <p class="entry-subtitle">Beyond "flat or globe": acintya, critique of scientism, and the July 1977 Vṛndāvana talks</p>
  <p class="entry-meta">Vṛndāvana conversation, July 5, 1977 (770705dcvrn) · SB 5.16.1, 5.20.38</p>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Did Prabhupāda teach "flat Earth" or the modern globe?</p>
        <p class="qa-a">Neither label fits cleanly. He stuck to <em>Bhū-maṇḍala</em>, the multi-tiered disc of the Fifth Canto described by Śukadeva Gosvāmī.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why did he distrust modern scientific theories?</p>
        <p class="qa-a">They rely on imperfect senses and shift every few years: empiricism says "probably," while received <em>śāstra</em> speaks with authority.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What was his answer to apparent 1977 paradoxes?</p>
        <p class="qa-a">Universal creation is <em>acintya</em> (inconceivable) to conditioned minds and must be accepted from the <em>Bhāgavatam</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Did he refuse to cite every modern measurement?</p>
        <p class="qa-a">No. In SB 5.16.1 (purport) he cites the 93-million-mile sunlight distance as a practical reference for Bhū-maṇḍala's radius.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">The False Dichotomy</h2>
    <p class="first-para"><span class="dc">Ś</span>rīla Prabhupāda's stance on the shape of the world cannot be flattened into "flat Earth vs. globe." In books and talks he rejected both western materialistic cosmography (a blind spinning ball without divine direction) and sentimental guesswork. He adhered strictly to <strong>Bhū-maṇḍala</strong>: a vast concentric disc of islands and oceans spanning 500 million <em>yojanas</em> around Mount Sumeru (125 million from Sumeru to Lokāloka, SB 5.20.38).</p>
    <p>When a modern figure helped convey scale without undermining spiritual truth, he used it practically, as in SB 5.16.1 where 93 million miles serves as a reference radius for Bhū-maṇḍala.</p>
    <h2>Kūpa-maṇḍūka-nyāya and Authority</h2>
    <p>During the July 5, 1977 Vṛndāvana discussion (<em>770705dcvrn</em>), Śrīla Prabhupāda invoked <em>kūpa-maṇḍūka-nyāya</em> (the frog in the well): a creature knowing only a pond tries to measure the Pacific or Atlantic Ocean by it. He pointed out that scientists once said flat, now say round, and will revise again later.</p>
    <p>That underlies his contrast between empirical "probably" and definite scriptural knowledge passed through Śukadeva Gosvāmī and Śrīla Viśvanātha Cakravartī Ṭhākura.</p>
    <h2>Acintya and the 1977 Talks</h2>
    <p>In the final months of his manifest <em>līlā</em> in 1977, disciples Bhakti-prema, Tamāla Kṛṣṇa, and Yaśodā-nandana prepared models for the Vedic Planetarium and asked how travel from Los Angeles to Japan fits inside Jambūdvīpa. Śrīla Prabhupāda cited <em>acintyāḥ khalu ye bhāvā na tāṁs tarkeṇa yojayet</em> (<em>Mahābhārata, Bhīṣma-parva</em> 5.22: do not subject the inconceivable to mundane logic) and urged careful, humble study of the Fifth Canto.</p>
  </div>

  <figure class="svg-fig compact">
    {fig8}
    <figcaption><strong>Figure 8.1.</strong> Contrast between the polarized modern debate (inside the frog-in-the-well limit) and Śrīla Prabhupāda's method: <em>śāstra</em> authority, <em>Bhū-maṇḍala</em>, and <em>acintya</em>.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>The cobbler and the banyan fruit (770705dcvrn):</strong> when Nārada reported that the Lord draws an elephant through a needle's eye, a proud scholar laughed. A cobbler believed at once, pointing to a tiny banyan fruit holding hundreds of seeds, each capable of growing a giant tree.</li>
      <li><strong>Documentary standard:</strong> all five quotes below are verified 1944–1977 words of Śrīla Prabhupāda. Illustrative reconstructions never appear as literal quotations in this book.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>"Learned scholars who are free from mistakes, illusions and propensities to cheat have thus described the planetary systems and their particular symptoms, measurements and locations. With great deliberation, they have established the truth that the distance between Sumeru and the mountain known as Lokāloka is one fourth of the diameter of the universe—or, in other words, 125,000,000 yojanas [1 billion miles]."</p>
        <p class="cite">SB 5.20.38 · <a href="https://vedabase.cc/sb/5/20/38/">vedabase.cc/sb/5/20/38/</a></p>
      </div>
      <div class="text-quote">
        <p>"In this verse it is stated that the planetary system known as Bhū-maṇḍala extends to the limits of the sunshine. According to modern science, the sunshine reaches earth from a distance of 93,000,000 miles. If we calculate according to this modern information, 93,000,000 miles can be considered the radius of Bhū-maṇḍala."</p>
        <p class="cite">SB 5.16.1, purport · <a href="https://vedabase.cc/sb/5/16/1/">vedabase.cc/sb/5/16/1/</a></p>
      </div>
      <div class="text-quote">
        <p>"Formerly they were under the impression the world is flat. And now they are saying round. So what they'll say after few years?"</p>
        <p class="cite">Conversation, July 5, 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></p>
      </div>
      <div class="text-quote">
        <p>Prabhupāda: "Everything you conceived, that is wrong."<br>Bhakti-prema: "Yes. Very good point."<br>Prabhupāda: "Yes. Therefore inconceivable."</p>
        <p class="cite">Conversation, July 5, 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></p>
      </div>
      <div class="text-quote">
        <p>"Some portion of the earth is flat. When you stand in any place you see flat, so for us to some extent it appears flat, but it is round. Simply keep faith that whatever we describe, that is a fact. After all, we are an insignificant creature in the universe, so whether you take the modern scientists or Sukadeva Goswami, it is inconceivable."</p>
        <p class="cite">Letter to Madhava, Vrindaban, Oct 3, 1976 · <a href="https://vedabase.cc/en/library/letters/letter-to-madhava-4/">letter-to-madhava-4</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away</div>
    <p><strong>1.</strong> Śrīla Prabhupāda refused to compress the Fifth Canto into "flat Earth" or "globe"; he centered authority in <em>Bhū-maṇḍala</em> and <em>śāstra</em>.</p>
    <p><strong>2.</strong> Facing 1977 Planetarium questions, he pointed to <em>acintya</em>: creation exceeds limited human logic.</p>
    <p><strong>3.</strong> He used modern figures pragmatically (SB 5.16.1) without ever subordinating Śukadeva Gosvāmī to empiricism.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRY 9 -->
<section class="entry" id="e9">
  <div class="entry-kicker">Spiritual Horizon · Entry 9</div>
  <h1 class="entry-title">Beyond the Cosmic Egg</h1>
  <p class="entry-subtitle">The seven coverings, the Causal Ocean, Brahmajyoti, and Goloka Vṛndāvana</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 3.13.34 · vedabase.cc</p>

  <figure class="hero-fig compact">
    <img src="{img_uri('ch8_beyond_universe.jpg')}" alt="Concentric cosmic shells opening outward into golden light and distant lotuses">
    <figcaption>The seven shells of the universe opening toward the eternal light of the spiritual world.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Questions &amp; Answers</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">What lies outside our spherical universe?</p>
        <p class="qa-a">Seven material coverings, each ten times thicker than the last, opening into the Causal Ocean (<em>Kāraṇodaka</em>) where Mahā-Viṣṇu reclines.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Is there only one universe like ours?</p>
        <p class="qa-a">No. Countless universes emerge from the pores of Mahā-Viṣṇu, each with its own Brahmā, Bhū-maṇḍala, and fourteen planes.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What ultimate destination does the Bhāgavatam describe?</p>
        <p class="qa-a">The eternal <em>Vaikuṇṭha</em> planets and, at their center, <em>Goloka Vṛndāvana</em>, Śrī Kṛṣṇa's personal abode, beyond the <em>Brahmajyoti</em>.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">In Depth</div>
  <div class="two-col">
    <h2 class="first-h2">Seven Coverings and Mahā-Viṣṇu</h2>
    <p class="first-para"><span class="dc">S</span>tudy of the fourteen planes, Bhū-maṇḍala, and towering ranges serves one practical aim: widen the reader's frame so our immediate corner is never mistaken for the whole.</p>
    <p>Each spherical universe sits wrapped in seven layers: <strong>earth, water, fire, air, ether, false ego, and total material energy (<em>mahat-tattva</em>)</strong>. Each shell is ten times thicker than the previous one. Outside them spreads the <strong>Causal Ocean (<em>Kāraṇodaka</em>)</strong>, where Mahā-Viṣṇu rests while issuing countless universes from the pores of His body.</p>
    <h2>Vaikuṇṭha and Goloka Vṛndāvana</h2>
    <p>Beyond the Causal Ocean shines the <strong>Brahmajyoti</strong> effulgence, holding the eternal planets of <strong>Vaikuṇṭha</strong>, free from birth, disease, old age, and death. At the center stands <strong>Goloka Vṛndāvana</strong>, Śrī Kṛṣṇa's own abode.</p>
    <p>The closing point circles back to the start: though our human body in Bhārata-varṣa is small and short-lived, it opens the way out of all seven coverings through loving devotional service.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Concrete Facts &amp; Curiosities</div>
    <ul>
      <li><strong>Cosmic proportion:</strong> beside countless universes floating from the pores of Mahā-Viṣṇu (SB 3.13.34), both the 80,000-mile cosmic Himālaya and the four-billion-mile Bhū-maṇḍala appear small.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">In the Texts · vedabase.cc</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>"All the sages uttered with great respect: O unconquerable enjoyer of all sacrifices, all glories and all victories unto You! You are moving in Your form of the personified Vedas, and in the hair holes of Your body the oceans are submerged. For certain reasons [to uplift the earth] You have now assumed the form of a boar."</p>
        <p class="cite">Śrīmad-Bhāgavatam 3.13.34 · <a href="https://vedabase.cc/sb/3/13/34/">vedabase.cc/sb/3/13/34/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">What You Take Away (Book Summary)</div>
    <p><strong>1.</strong> <em>Brahmāṇḍa</em> is spherical; <em>Bhū-maṇḍala</em> is its flat central disc with fourteen planes; our physical Earth (<em>bhū-gola</em>) is a spheroid inside Bhārata-varṣa.</p>
    <p><strong>2.</strong> The two Himalayas connect via the Ganges, real peaks and rivers, multidimensional perception, and nested scale projection. As Śrīla Prabhupāda taught in 1977, creation is <em>acintya</em>.</p>
    <p><strong>3.</strong> Neither impersonal gravity nor "density alone" replaces the final cause: everything stays held together by Kṛṣṇa's personal energy, whose eternal home waits past the seven coverings.</p>
  </div>

  {ORNAMENT}
</section>

<!-- APPENDIX -->
<section class="entry" id="apendice">
  <div class="entry-kicker">Appendix · Quick Reference</div>
  <h1 class="entry-title">Core Glossary &amp; Verified References</h1>
  <p class="entry-subtitle">Sixteen key Sanskrit terms and twenty verified citations linked directly to vedabase.cc</p>

  <div class="section-bar">Glossary</div>
  <div class="glossary-cols">
    <div class="glossary-item"><strong>Acintya:</strong> "inconceivable." Vedic principle stating that the Lord's potency and universal layout surpass mundane logic and thought (<em>acintyāḥ khalu ye bhāvā</em>).</div>
    <div class="glossary-item"><strong>Ākarṣaṇa-śakti:</strong> "power of attraction." Bhāskarācārya's term (<em>Siddhānta-śiromaṇi</em>) for the force pulling objects toward the center of the spherical Earth. Not density.</div>
    <div class="glossary-item"><strong>Ayanāṁśa / ayana-calana:</strong> slow angular shift caused by equinox precession (~25,772-year cycle), separating sidereal Vedic and tropical zodiacs.</div>
    <div class="glossary-item"><strong>Bhārata-varṣa:</strong> southern region of Jambūdvīpa; the lone <em>karma-kṣetra</em> where humans can practice <em>bhakti</em> and exit <em>saṁsāra</em>. Today it names the Indian peninsula.</div>
    <div class="glossary-item"><strong>Bhū-gola:</strong> literally "earth sphere" or globe. SB 5.20.38 uses it for the cosmic sphere tied to Bhū-maṇḍala; <em>Sūrya-siddhānta</em> uses it for our spherical planet.</div>
    <div class="glossary-item"><strong>Bhū-maṇḍala:</strong> horizontal lotus-shaped circular disc bisecting the universe, with seven islands and seven oceans out to Mount Lokāloka.</div>
    <div class="glossary-item"><strong>Bila-svarga:</strong> seven subterranean planetary systems (Atala to Pātāla), opulent and jewel-lit, distinct from Naraka (hell).</div>
    <div class="glossary-item"><strong>Brahmāṇḍa:</strong> "egg of Brahmā," the spherical material universe wrapped in seven shells within the Causal Ocean.</div>
    <div class="glossary-item"><strong>Dhruvaloka:</strong> planet of Mahārāja Dhruva (the polestar), fixed pivot around which luminaries turn in SB 5.23.</div>
    <div class="glossary-item"><strong>Jambūdvīpa:</strong> central island of Bhū-maṇḍala, divided into nine <em>varṣas</em> around golden Mount Sumeru.</div>
    <div class="glossary-item"><strong>Kāla-cakra:</strong> "wheel of time." Celestial frame sweeping constellations and planets around Dhruvaloka.</div>
    <div class="glossary-item"><strong>Kūpa-maṇḍūka-nyāya:</strong> "logic of the frog in the well." Analogy for judging the entire universe solely by local experience.</div>
    <div class="glossary-item"><strong>Lokāloka:</strong> vast outer ring mountain encircling the seven oceans, marking the limit of sunlight (125M <em>yojanas</em> from Sumeru).</div>
    <div class="glossary-item"><strong>Śāstra:</strong> revealed scripture received in authoritative disciplic succession, contrasted with speculation from imperfect senses.</div>
    <div class="glossary-item"><strong>Uttarāyaṇa / Dakṣiṇāyana:</strong> apparent annual movement of the sun northward (December–June) and southward (June–December).</div>
    <div class="glossary-item"><strong>Yojana:</strong> classical distance unit, commonly rendered in Śrīla Prabhupāda's books as about 8 miles (~12.9 km).</div>
  </div>

  <div class="section-bar">Verified References Table (vedabase.cc)</div>
  <table class="allow-break">
    <thead>
      <tr>
        <th style="width: 18%">Reference</th>
        <th style="width: 50%">Topic Covered in This Encyclopedia</th>
        <th style="width: 32%">Verified Link</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>BG 15.13</strong></td><td>Kṛṣṇa holds planets in orbit by His energy.</td><td><a href="https://vedabase.cc/bg/15/13/">vedabase.cc/bg/15/13/</a></td></tr>
      <tr><td><strong>SB 3.13.34</strong></td><td>Countless universes in Mahā-Viṣṇu's pores; Varāhadeva.</td><td><a href="https://vedabase.cc/sb/3/13/34/">vedabase.cc/sb/3/13/34/</a></td></tr>
      <tr><td><strong>SB 5.4.9</strong></td><td>Narrowing of Bhārata-varṣa (Himalayas to Cape Comorin).</td><td><a href="https://vedabase.cc/sb/5/4/9/">vedabase.cc/sb/5/4/9/</a></td></tr>
      <tr><td><strong>SB 5.16.1</strong></td><td>Bhū-maṇḍala sunlight radius (93M miles reference).</td><td><a href="https://vedabase.cc/sb/5/16/1/">vedabase.cc/sb/5/16/1/</a></td></tr>
      <tr><td><strong>SB 5.16.4</strong></td><td>Limits of human speculation about the universe.</td><td><a href="https://vedabase.cc/sb/5/16/4/">vedabase.cc/sb/5/16/4/</a></td></tr>
      <tr><td><strong>SB 5.16.5</strong></td><td>Lotus-like Bhū-maṇḍala and circular Jambūdvīpa.</td><td><a href="https://vedabase.cc/sb/5/16/5/">vedabase.cc/sb/5/16/5/</a></td></tr>
      <tr><td><strong>SB 5.16.7</strong></td><td>Mount Sumeru in Ilāvṛta-varṣa (100,000 <em>yojanas</em> tall).</td><td><a href="https://vedabase.cc/sb/5/16/7/">vedabase.cc/sb/5/16/7/</a></td></tr>
      <tr><td><strong>SB 5.16.9</strong></td><td>Niṣadha, Hemakūṭa, and Himālaya (10,000 <em>yojanas</em> each).</td><td><a href="https://vedabase.cc/sb/5/16/9/">vedabase.cc/sb/5/16/9/</a></td></tr>
      <tr><td><strong>SB 5.16.10</strong></td><td>Limits of empirical testing versus the <em>Bhāgavatam</em>.</td><td><a href="https://vedabase.cc/sb/5/16/10/">vedabase.cc/sb/5/16/10/</a></td></tr>
      <tr><td><strong>SB 5.17.9</strong></td><td>Alakanandā Ganges branch to Gaṅgā-sāgara and Prayāga.</td><td><a href="https://vedabase.cc/sb/5/17/9/">vedabase.cc/sb/5/17/9/</a></td></tr>
      <tr><td><strong>SB 5.19.16–18</strong></td><td>Actual Indian mountains and rivers inside Bhārata-varṣa.</td><td><a href="https://vedabase.cc/sb/5/19/16/">vedabase.cc/sb/5/19/16/</a></td></tr>
      <tr><td><strong>SB 5.19.20–21</strong></td><td><em>Bhakti-yoga</em> and demigods' praise of Bhārata-varṣa.</td><td><a href="https://vedabase.cc/sb/5/19/21/">vedabase.cc/sb/5/19/21/</a></td></tr>
      <tr><td><strong>SB 5.20.2</strong></td><td>Jambūdvīpa (100,000 <em>yojanas</em>), salt ocean, Plakṣadvīpa.</td><td><a href="https://vedabase.cc/sb/5/20/2/">vedabase.cc/sb/5/20/2/</a></td></tr>
      <tr><td><strong>SB 5.20.35, 38</strong></td><td>Golden land, Lokāloka (125M <em>yojanas</em>), Viśvanātha Cakravartī.</td><td><a href="https://vedabase.cc/sb/5/20/38/">vedabase.cc/sb/5/20/38/</a></td></tr>
      <tr><td><strong>SB 5.21.4, 8–9, 12</strong></td><td>Annual solar cycle, day/night opposition, solar speed.</td><td><a href="https://vedabase.cc/sb/5/21/4/">vedabase.cc/sb/5/21/4/</a></td></tr>
      <tr><td><strong>SB 5.22.2</strong></td><td>Potter's wheel and ants analogy (<em>kāla-cakra</em>).</td><td><a href="https://vedabase.cc/sb/5/22/2/">vedabase.cc/sb/5/22/2/</a></td></tr>
      <tr><td><strong>SB 5.23.2–3</strong></td><td>Dhruvaloka, <em>vāyu</em>, clouds, birds, Boeings, and gravity critique.</td><td><a href="https://vedabase.cc/sb/5/23/3/">vedabase.cc/sb/5/23/3/</a></td></tr>
      <tr><td><strong>SB 5.24.7</strong></td><td>Seven subterranean planetary systems (<em>bila-svarga</em>).</td><td><a href="https://vedabase.cc/sb/5/24/7/">vedabase.cc/sb/5/24/7/</a></td></tr>
      <tr><td><strong>SB 5.25.1–2</strong></td><td>Ananta Śeṣa (30,000 <em>yojanas</em> below Pātāla) and mustard seed.</td><td><a href="https://vedabase.cc/sb/5/25/1/">vedabase.cc/sb/5/25/1/</a></td></tr>
      <tr><td><strong>770705dcvrn</strong></td><td>Room conversation on Bhū-maṇḍala (Vṛndāvana, July 5, 1977).</td><td><a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a></td></tr>
    </tbody>
  </table>

  <p class="small-note">Additional historical and scientific sources referenced in context: <em>Mahābhārata</em> (<em>Bhīṣma-parva</em> 5.22), <em>Caitanya-caritāmṛta</em> (<em>Ādi-līlā</em> 9.41), <em>Sūrya-siddhānta</em> (Ch. 12, <em>Bhūgolādhyāya</em>), <em>Āryabhaṭīya</em> (Āryabhaṭa, 5th c.), <em>Siddhānta-śiromaṇi</em> (Bhāskarācārya, 12th c.), and Fifth Canto cosmology studies by Sadāpūta dāsa (Richard L. Thompson).</p>
</section>

</body>
</html>
"""


def main():
    html = build_html()
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {HTML_OUT} ({len(html):,} chars)")

    cleaned = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    outside_quotes = re.sub(r'<div class="text-quote">.*?</div>', "", cleaned, flags=re.S)
    em_hits = [ln for ln in outside_quotes.splitlines() if "—" in ln]
    print(f"EM_DASHES_OUTSIDE_QUOTES: {len(em_hits)}")
    for h in em_hits:
        print("  ", h.strip()[:120])

    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    banned = [
        "delve", "tapestry", "testament to", "navigate the landscape", "realm of",
        "unlock", "unleash", "harness", "elevate", "leverage", "robust", "seamless",
        "cutting-edge", "game-changer", "synergy", "foster", "cultivate", "resonate",
        "underscore", "myriad", "plethora", "host of", "crucial", "vital", "essential",
        "it's not just", "at the end of the day", "bottom line", "worth noting",
        "important to note", "dive in", "embark on a journey",
    ]
    low = outside_quotes.lower()
    banned_hits = [w for w in banned if re.search(rf"\b{re.escape(w)}\b", low)]
    print(f"BANNED_WORDS_HITS: {banned_hits}")

    res = subprocess.run(
        ["weasyprint", str(HTML_OUT), str(PDF_OUT)],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print("WEASYPRINT STDERR:\n", res.stderr)
        raise SystemExit(res.returncode)
    if res.stderr.strip():
        print("WEASYPRINT WARNINGS:\n", res.stderr.strip()[:2000])
    print(f"Built {PDF_OUT} ({PDF_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
