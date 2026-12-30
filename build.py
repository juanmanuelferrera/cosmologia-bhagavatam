#!/usr/bin/env python3
"""Build 'El Universo del Śrīmad-Bhāgavatam' (two-column Q&A encyclopedia edition) via WeasyPrint."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "book.html"
PDF_OUT = ROOT / "El-Universo-del-Bhagavatam.pdf"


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

/* Trim matching El Mundo Védico: 170 x 240 mm */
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
    content: "El Universo del Śrīmad-Bhāgavatam";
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
    content: "El Universo del Śrīmad-Bhāgavatam";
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

/* Cover: El Mundo Védico espresso and gold style */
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

/* Front matter (Portadilla + Colofón) */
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

/* Preguntas y Respuestas band */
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

/* Section band label before two-col prose */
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

/* Curiosidades y datos concretos box */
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

.curio-box p {{
  font-size: 8.55pt;
  line-height: 1.33;
  margin: 0 0 0.85mm 0;
  text-align: left;
}}

.curio-box p:last-child {{
  margin-bottom: 0;
}}

/* Full-width EN LOS TEXTOS panel */
.texts-panel {{
  border-top: 0.6pt solid #A8823A;
  border-bottom: 0.35pt solid #A8823A;
  padding: 1.5mm 0 1.5mm 0;
  margin: 1.5mm 0 1.6mm 0;
  break-inside: avoid;
}}

.texts-panel.allow-break {{
  break-inside: auto;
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

/* Qué te llevas closing summary box */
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

figure.hero-fig.compact img {{
  max-height: 31mm;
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
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>El Universo del Śrīmad-Bhāgavatam</title>
  <style>{build_css()}</style>
</head>
<body>

<!-- PORTADA -->
<section class="cover">
  <div class="cover-frame">
    <span class="cover-corner tl"></span>
    <span class="cover-corner tr"></span>
    <span class="cover-corner bl"></span>
    <span class="cover-corner br"></span>
  </div>
  <div class="cover-inner">
    <div class="cover-kicker">El Universo del</div>
    <h1 class="cover-title">Śrīmad-Bhāgavatam</h1>
    {ORNAMENT_COVER}
    <p class="cover-subtitle">Guía enciclopédica ilustrada de cosmología védica</p>
    <p class="cover-meta">Preguntas y respuestas · Detalles · Curiosidades · Textos</p>
    <div class="cover-medallion">
      <img src="{img_uri('cover.jpg')}" alt="Ilustración de Bhū-maṇḍala dentro de la esfera cósmica">
    </div>
    <div class="cover-author">
      <div class="cover-author-main">Basado en las obras originales de Śrīla Prabhupāda</div>
      <div class="cover-author-sub">vedabase.cc/es · Edición de estudio</div>
    </div>
  </div>
</section>

<!-- PORTADILLA Y COLOFÓN -->
<section class="front-page">
  <div class="half-title">
    <div class="half-title-kicker">Enciclopedia de estudio</div>
    <h1>El Universo del<br>Śrīmad-Bhāgavatam</h1>
    {ORNAMENT}
    <p>Catorce planos · Dos Himalayas · Gravedad y densidad · Acintya</p>
  </div>
  <div class="colophon">
    <p><strong>Edición enciclopédica ilustrada (2026)</strong></p>
    <p>Todas las citas escriturales reproducen literalmente las ediciones en español basadas en los libros originales de Su Divina Gracia A. C. Bhaktivedanta Swami Prabhupāda, consultadas en <a href="https://vedabase.cc/es/">vedabase.cc/es</a>. Las citas de la conversación en Vṛndāvana del 5 de julio de 1977 proceden de la transcripción íntegra en <a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a>.</p>
    <p>Los esquemas geométricos y astronómicos sirven como apoyo visual didáctico. No sustituyen el estudio del Canto 5 del <em>Śrīmad-Bhāgavatam</em> ni la guía recibida en sucesión discipular. Composición en EB Garamond.</p>
  </div>
</section>

<!-- ÍNDICE -->
<section class="toc-page">
  <div class="toc-kicker">Contenido</div>
  <h1 class="toc-title">Índice</h1>
  <ul class="toc-list">
    <li class="toc-item"><a href="#intro"><span class="toc-num">Intro</span><span class="toc-label">Cómo leer esta enciclopedia</span></a><span class="toc-sub">El método en tres capas y la advertencia de Śukadeva Gosvāmī (SB 5.16.4)</span></li>
    <li class="toc-item"><a href="#e1"><span class="toc-num">Entrada 1</span><span class="toc-label">Los catorce planos del universo</span></a><span class="toc-sub">Jerarquía vertical, bila-svarga, Naraka, distancias y conexión con la Tierra</span></li>
    <li class="toc-item"><a href="#e2"><span class="toc-num">Entrada 2</span><span class="toc-label">¿Esférico o plano? Las tres escalas</span></a><span class="toc-sub">Brahmāṇḍa, el disco de Bhū-maṇḍala y nuestra Tierra física (bhū-gola)</span></li>
    <li class="toc-item"><a href="#e3"><span class="toc-num">Entrada 3</span><span class="toc-label">Dónde vivimos: Jambūdvīpa y Bhārata-varṣa</span></a><span class="toc-sub">Monte Sumeru, los nueve varṣas, bhoga-bhūmi frente a karma-kṣetra</span></li>
    <li class="toc-item"><a href="#e4"><span class="toc-num">Entrada 4</span><span class="toc-label">Cómo están conectados los dos Himalayas</span></a><span class="toc-sub">Escala cósmica y física, el Ganges, ríos reales y proyección entre planos</span></li>
    <li class="toc-item"><a href="#e5"><span class="toc-num">Entrada 5</span><span class="toc-label">Ananta Śeṣa, las dos aguas, polos e inclinación</span></a><span class="toc-sub">Lavaṇodadhi vs. Garbhodaka, seis meses de sol polar y ángulo de 23,5°</span></li>
    <li class="toc-item"><a href="#e6"><span class="toc-num">Entrada 6</span><span class="toc-label">¿Gira la Tierra o gira el cielo?</span></a><span class="toc-sub">Kāla-cakra, Āryabhaṭa, marcos de referencia y movimientos lentos</span></li>
    <li class="toc-item"><a href="#e7"><span class="toc-num">Entrada 7</span><span class="toc-label">Australia, gravedad, aire y densidad</span></a><span class="toc-sub">Ākarṣaṇa-śakti, mandarinas, mariposas y el vaso con capas</span></li>
    <li class="toc-item"><a href="#e8"><span class="toc-num">Entrada 8</span><span class="toc-label">La postura de Śrīla Prabhupāda</span></a><span class="toc-sub">Más allá de «plana o redonda», acintya y los diálogos de 1977 en Vṛndāvana</span></li>
    <li class="toc-item"><a href="#e9"><span class="toc-num">Entrada 9</span><span class="toc-label">Más allá del huevo cósmico</span></a><span class="toc-sub">Las siete cubiertas, el Océano Causal, Brahmajyoti y Goloka Vṛndāvana</span></li>
    <li class="toc-item"><a href="#apendice"><span class="toc-num">Apéndice</span><span class="toc-label">Glosario esencial y referencias verificadas</span></a><span class="toc-sub">Dieciséis términos sánscritos y tabla de veinte citas con enlace directo</span></li>
  </ul>
</section>

<!-- INTRODUCCIÓN -->
<section class="entry" id="intro">
  <div class="entry-kicker">Introducción · Método</div>
  <h1 class="entry-title">Cómo leer esta enciclopedia</h1>
  <p class="entry-subtitle">Antes de dibujar mapas, el Śrīmad-Bhāgavatam señala el límite de los sentidos humanos</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16.4 · vedabase.cc/es</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Para qué sirve este libro?</p>
        <p class="qa-a">Reúne en orden lógico las dudas habituales sobre el Canto 5: los catorce planos, la forma del universo, la conexión entre los dos Himalayas, la rotación, los polos, la gravedad y la postura de Śrīla Prabhupāda.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Cómo se organiza cada entrada?</p>
        <p class="qa-a">Empieza con respuestas directas en <em>Preguntas y respuestas</em>, amplía en dos columnas con esquemas y tablas, añade <em>Curiosidades</em> concretas, incluye citas literales en <em>En los textos</em> y cierra con tres ideas en <em>Qué te llevas</em>.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Dos errores frecuentes</h2>
    <p class="first-para"><span class="dc">L</span>os capítulos cosmológicos del Quinto Canto suelen leerse desde dos extremos opuestos. El primero descarta las cifras como poesía mítica. El segundo intenta encajarlas en un mapa tridimensional plano y rígido, negando observaciones básicas de la geografía y de la física.</p>
    <p>Antes de describir un solo océano o cordillera, Śukadeva Gosvāmī marca un punto intermedio y sobrio: reconoce que nadie dentro del mundo material posee sentidos perfectos para abarcar la energía del Señor mediante especulación.</p>
    <h2>Tres capas que nunca se mezclan</h2>
    <p>A lo largo de estas entradas se separan tres planos de información para evitar confusiones:</p>
    <ul>
      <li><strong>Lo que afirma el verso:</strong> citas literales en español de <em>vedabase.cc/es</em> y pasajes fieles de la transcripción del 5 de julio de 1977.</li>
      <li><strong>Lo que explican los <em>ācāryas</em>:</strong> comentarios de Śrīla Viśvanātha Cakravartī Ṭhākura y Śrīla Prabhupāda, más la tradición astronómica clásica (<em>Jyotiṣa</em>).</li>
      <li><strong>Lo que miden la física y la astronomía:</strong> hechos observables dentro de nuestro rango sensorial (achatamiento polar, péndulo de Foucault, flotabilidad, caída libre).</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>«El gran <em>ṛṣi</em> Śukadeva Gosvāmī dijo: Mi querido rey, la expansión de la energía material de la Suprema Personalidad de Dios no tiene límites. El mundo material es una transformación de las cualidades materiales [<em>sattva-guṇa, rajo-guṇa</em> y <em>tamo-guṇa</em>]; sin embargo, nadie podría explicarlo perfectamente ni aunque viviese tanto tiempo como Brahmā. En el mundo material no hay nadie perfecto, y una persona imperfecta no puede describir el universo material correctamente, ni siquiera después de entregarse a la especulación durante mucho tiempo. ¡Oh, rey!, aun así, trataré de describirte sus regiones más importantes, como Bhū-golaka [Bhūloka], con sus nombres, formas, dimensiones y diversas características.»</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.16.4 · <a href="https://vedabase.cc/es/sb/5/16/4/">vedabase.cc/es/sb/5/16/4/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> El Quinto Canto no es un manual de carreteras ni un texto para negar lo que ves cada día: describe un cosmos jerárquico orientado al despertar espiritual.</p>
    <p><strong>2.</strong> Separar verso, comentario de los <em>ācāryas</em> y medición física elimina la mayoría de las contradicciones aparentes.</p>
    <p><strong>3.</strong> Todas las citas de Śrīla Prabhupāda en este volumen son documentadas y verificables en <em>vedabase.cc</em>.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 1 -->
<section class="entry" id="e1">
  <div class="entry-kicker">Cosmología · Entrada 1</div>
  <h1 class="entry-title">Los catorce planos del universo</h1>
  <p class="entry-subtitle">Dónde vivimos, qué hay arriba y abajo, y cómo se conectan esos planos con la Tierra visible</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16–26 · vedabase.cc/es</p>

  <figure class="hero-fig">
    <img src="{img_uri('ch1_fourteen_planes.jpg')}" alt="Corte artístico de los planos celestiales, el loto central, las cavernas subterráneas y las aguas cósmicas">
    <figcaption>Esquema visual vertical: planos celestiales, disco medio de Bhū-maṇḍala, moradas subterráneas y océano cósmico.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Cómo organiza el Bhāgavatam el universo?</p>
        <p class="qa-a">Como una jerarquía de catorce planos de existencia (<em>lokas</em>) ordenados por nivel de conciencia, karma y tipo de cuerpo, no solo como espacio vacío con rocas aisladas.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Los siete planos inferiores son el infierno?</p>
        <p class="qa-a">No. Se llaman <em>bila-svarga</em> («cielos subterráneos») y son regiones opulentas iluminadas por joyas. Los planetas infernales (<em>Naraka</em>) están debajo de Pātāla.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Cómo se conectan esos planos con nuestra Tierra?</p>
        <p class="qa-a">No se accede a ellos solo viajando en línea recta. Con un cuerpo humano en <em>Kali-yuga</em> percibimos la franja física tridimensional; los demás planos operan en niveles más sutiles según conciencia y karma.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Qué hay debajo de todo el sistema?</p>
        <p class="qa-a">Debajo de Pātāla están <em>Naraka</em> y, 30.000 <em>yojanas</em> más abajo, Ananta Śeṣa reposando sobre el Océano Garbhodaka, sosteniendo el conjunto.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Los siete planos superiores</h2>
    <p class="first-para"><span class="dc">E</span>n los capítulos 16 al 26 del Canto 5, el universo material (<em>brahmāṇḍa</em>) aparece estructurado de arriba abajo en siete niveles superiores (contando el plano medio) y siete inferiores:</p>
    <ul>
      <li><strong>Satyaloka (Brahmaloka):</strong> morada de Brahmā y seres liberados en vida que aguardan pasar al mundo espiritual.</li>
      <li><strong>Tapoloka y Janaloka:</strong> moradas de sabios y yoguis dedicados a la austeridad profunda (<em>tapas</em>) y al celibato estricto.</li>
      <li><strong>Maharloka:</strong> residencia de sabios como Bhṛgu. Junto con los tres anteriores, no se destruye durante la noche de Brahmā.</li>
      <li><strong>Svarloka (Svarga):</strong> planetas celestiales de los semidioses (Indra y otros), dedicados al disfrute piadoso de larga duración.</li>
      <li><strong>Bhuvarloka:</strong> espacio intermedio sobre la Tierra donde circulan el Sol, la Luna, los planetas y seres sutiles (<em>siddhas, cāraṇas, yakṣas</em>).</li>
      <li><strong>Bhūrloka (Bhū-maṇḍala):</strong> el plano medio donde nos encontramos, cuya isla central aloja a Bhārata-varṣa.</li>
    </ul>
    <h2>Los siete planos inferiores (bila-svarga)</h2>
    <p>Debajo de Bhū-maṇḍala se escalonan <strong>Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala y Pātāla</strong>, separados entre sí por <strong>10.000 <em>yojanas</em> cada uno</strong> (70.000 <em>yojanas</em> en total ≈ 560.000 millas / ~900.000 km). Sus habitantes son <em>asuras</em> y <em>nāgas</em> que viven en mansiones opulentas sin necesidad de luz solar, pues las joyas iluminan el entorno.</p>
    <p>Bajo Pātāla se sitúan los <strong>planetas infernales (<em>Naraka</em>, cap. 26)</strong>, estaciones temporales de corrección kármica. Y <strong>30.000 <em>yojanas</em> (~240.000 millas) debajo de Pātāla</strong> (~100.000 <em>yojanas</em> bajo Bhū-maṇḍala) está Ananta Śeṣa sobre el <strong>Océano Garbhodaka</strong> (SB 5.25.1).</p>
    <h2>Conexión con la Tierra que vemos</h2>
    <p>En la visión del <em>Bhāgavatam</em>, lo que uno percibe depende de sus sentidos y de su conciencia. El cuerpo físico actual en <em>Kali-yuga</em> solo capta el nivel tridimensional de Bhārata-varṣa. Los planos celestiales, los otros <em>varṣas</em> y los <em>bila-svargas</em> coexisten dentro de la misma estructura cósmica, pero en registros perceptivos sutiles.</p>
  </div>

  <figure class="svg-fig">
    {fig1}
    <figcaption><strong>Figura 1.1.</strong> Corte vertical esquemático del <em>brahmāṇḍa</em> con los siete planos superiores, Bhū-maṇḍala, los siete <em>bila-svargas</em>, Naraka, Ananta Śeṣa y el Océano Garbhodaka (alturas no a escala lineal).</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Refugio en la disolución parcial:</strong> durante la «noche de Brahmā», los tres planos bajos (Bhū, Bhuvar y Svar) quedan sumergidos en la disolución, pero Maharloka, Janaloka, Tapoloka y Satyaloka permanecen intactos.</li>
      <li><strong>Distancia total hacia abajo:</strong> sumando los siete niveles subterráneos (70.000 <em>yojanas</em>) y el tramo hasta Ananta Śeṣa (30.000 <em>yojanas</em>), el fondo donde reposa Śeṣa se sitúa a unas 100.000 <em>yojanas</em> (~1.290.000 km) debajo de Bhū-maṇḍala.</li>
      <li><strong>Sin luz del Sol, pero con brillo:</strong> en <em>bila-svarga</em> no hay día y noche solares; la luminosidad proviene de gemas incrustadas en la arquitectura y en las capuchas de los <em>nāgas</em>.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>«Mi querido rey, por debajo de la Tierra hay otros siete planetas, cuyos nombres son Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala y Pātāla. Te he hablado ya de la situación de los sistemas planetarios de la Tierra. Las medidas de ancho y largo de los siete sistemas planetarios inferiores son idénticas a las de la Tierra.»</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.24.7 · <a href="https://vedabase.cc/es/sb/5/24/7/">vedabase.cc/es/sb/5/24/7/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> El universo del <em>Bhāgavatam</em> se ordena en catorce planos según conciencia, karma y tipo de cuerpo.</p>
    <p><strong>2.</strong> Los siete planos inferiores (<em>bila-svarga</em>) no son el infierno; <em>Naraka</em> está debajo de Pātāla y Ananta Śeṣa reposa 30.000 <em>yojanas</em> aún más abajo.</p>
    <p><strong>3.</strong> Nuestros sentidos en <em>Kali-yuga</em> solo captan la franja física de nuestro plano; el acceso a otros planos requiere cualificación distinta.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 2 -->
<section class="entry" id="e2">
  <div class="entry-kicker">Geometría cósmica · Entrada 2</div>
  <h1 class="entry-title">¿Esférico o plano? Las tres escalas</h1>
  <p class="entry-subtitle">Por qué Brahmāṇḍa, Bhū-maṇḍala y bhū-gola describen objetos de tamaño distinto</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.16.1, 5.16.5, 5.20.2, 5.20.35, 5.20.38 · Sūrya-siddhānta cap. 12</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Bhū-maṇḍala es redondo, esférico o plano?</p>
        <p class="qa-a">Redondo y plano: un disco circular horizontal (no una esfera) que corta por la mitad el interior esférico del universo.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Contradice eso que nuestra Tierra sea esférica?</p>
        <p class="qa-a">No. <em>Bhū-maṇḍala</em> mide unos 4.000 millones de millas (la escala del plano completo del sistema planetario). Nuestra Tierra física es <em>bhū-gola</em>, una esfera situada dentro de Bhārata-varṣa.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Qué forma exacta tiene bhū-gola?</p>
        <p class="qa-a">Es casi una esfera perfecta, ligeramente achatada en los polos (esferoide oblato): radio ecuatorial ~6.378 km frente a polar ~6.357 km (21 km de diferencia = 0,33 %).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué hay dos cifras para Jambūdvīpa?</p>
        <p class="qa-a">SB 5.16.5 cita «un millón de <em>yojanas</em>», mientras SB 5.20.2 da 100.000 <em>yojanas</em> (<em>eka-lakṣa</em>), la cifra purāṇica estándar que encaja con la suma acumulada hasta Lokāloka.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig compact">
    {fig2}
    <figcaption><strong>Figura 2.1.</strong> Las tres escalas: (A) la esfera del universo (<em>brahmāṇḍa</em>), (B) el disco horizontal plano de Bhū-maṇḍala y (C) nuestra Tierra esférica (<em>bhū-gola</em>) dentro de Bhārata-varṣa.</figcaption>
  </figure>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">1. Brahmāṇḍa: el huevo esférico</h2>
    <p class="first-para"><span class="dc">G</span>ran parte del debate actual nace de usar la palabra «Tierra» para tres cosas distintas. La primera es <em>brahmāṇḍa</em>, literalmente «huevo de Brahmā»: una esfera hueca de <strong>500 millones de <em>yojanas</em></strong> de diámetro interior (~4.000 millones de millas, tomando 1 <em>yojana</em> ≈ 8 millas o 12,9 km en los libros de Śrīla Prabhupāda).</p>
    <h2>2. Bhū-maṇḍala: el disco horizontal</h2>
    <p>En sánscrito, <em>maṇḍala</em> significa círculo, anillo o disco. Bhū-maṇḍala es un plano horizontal con forma de flor de loto situado a media altura de la esfera universal. En SB 5.16.5, su isla central, Jambūdvīpa, se describe como <em>samavartulo yathā puṣkara-patram</em> («redonda como la hoja de una flor de loto»).</p>
    <p>Alrededor de Jambūdvīpa se alternan <strong>siete islas concéntricas (<em>dvīpas</em>) y siete océanos</strong>: agua salada, jugo de caña, licor, <em>ghee</em>, leche, yogur y agua dulce. Más allá del último océano se extiende una tierra dorada brillante como un espejo (SB 5.20.35), cerrada por la cordillera circular de <strong>Lokāloka</strong>, a <strong>125 millones de <em>yojanas</em></strong> desde Sumeru (SB 5.20.38), que marca el límite de la luz solar.</p>
    <h2>3. Bhū-gola: nuestro planeta físico</h2>
    <p>A diferencia de <em>maṇḍala</em> (disco), <strong><em>gola</em> significa esfera o globo</strong>. En SB 5.20.38 el término <em>bhū-gola</em> designa la esfera universal ligada a Bhū-maṇḍala; en la astronomía védica clásica (<em>Sūrya-siddhānta</em>, cap. 12, <em>Bhūgolādhyāya</em>) nombra directamente a <strong>nuestro planeta Tierra</strong> como una esfera suspendida en el espacio.</p>
    <p>Geodésicamente, el achatamiento polar de apenas <strong>0,33 %</strong> debido al efecto centrífugo es imperceptible a simple vista desde el espacio: la diferencia entre el diámetro ecuatorial y el polar es de solo 42 km en una esfera de ~12.742 km.</p>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 24%">Término</th>
        <th style="width: 19%">Forma</th>
        <th style="width: 25%">Escala aproximada</th>
        <th style="width: 32%">Qué designa</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Brahmāṇḍa</strong></td>
        <td>Esfera</td>
        <td>Ø 500 M de <em>yojanas</em></td>
        <td>Interior completo del universo material.</td>
      </tr>
      <tr>
        <td><strong>Bhū-maṇḍala</strong></td>
        <td>Disco plano</td>
        <td>~4.000 M de millas</td>
        <td>Plano medio del sistema planetario (comparable a la eclíptica).</td>
      </tr>
      <tr>
        <td><strong>Bhū-gola (Tierra)</strong></td>
        <td>Esferoide oblato</td>
        <td>Ø ~12.742 km (0,33 %)</td>
        <td>El planeta físico en el que caminamos, dentro de Bhārata-varṣa.</td>
      </tr>
    </tbody>
  </table>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>El margen libre según Viśvanātha Cakravartī Ṭhākura (SB 5.20.38):</strong> en su comentario sánscrito (verso citado íntegro en la Entrada 8), calcula que el disco completo de Bhū-maṇḍala mide algo menos de 500 millones de <em>yojanas</em> y deja un espacio vacío de <strong>17 <em>lakhs</em> (1,7 millones de <em>yojanas</em>)</strong> en cada dirección entre el borde del disco y la pared del huevo cósmico. Así resulta concebible que Ananta Śeṣa sostenga el disco y que Varāhadeva lo rescate tras sumergirse.</li>
      <li><strong>Referencia moderna en SB 5.16.1:</strong> en el significado de ese verso, Śrīla Prabhupāda toma la distancia Tierra-Sol (93 millones de millas / 150 millones de km) como referencia aproximada para ilustrar el radio de Bhū-maṇḍala hasta donde llega la luz solar.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«El sistema planetario conocido como Bhū-maṇḍala tiene la forma de una flor de loto, y sus siete islas son como el verticilo de esa flor. En el centro de ese verticilo está la isla de Jambūdvīpa, que mide un millón de yojanas [unos trece millones de kilómetros] de largo y de ancho. Jambūdvīpa es redonda como la hoja de una flor de loto.»</p>
        <p class="cite">SB 5.16.5 · <a href="https://vedabase.cc/es/sb/5/16/5/">vedabase.cc/es/sb/5/16/5/</a></p>
      </div>
      <div class="text-quote">
        <p>«Del mismo modo que el monte Sumeru está rodeado por Jambūdvīpa, Jambūdvīpa también está rodeada por un océano de agua salada. Jambūdvīpa tiene una anchura de 100 000 yojanas [1 290 000 kilómetros]; esa misma es también la anchura del océano de agua salada. Así como el foso que rodea un fortín está a veces rodeado por un bosque ajardinado, el océano de agua salada que rodea a Jambūdvīpa está rodeado a su vez por Plakṣadvīpa. Plakṣadvīpa es el doble de ancha que el océano de agua salada, o en otras palabras, su anchura es de 200 000 yojanas [2 580 000 kilómetros].»</p>
        <p class="cite">SB 5.20.2 · <a href="https://vedabase.cc/es/sb/5/20/2/">vedabase.cc/es/sb/5/20/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> Universo esférico (<em>brahmāṇḍa</em>) → disco circular plano (<em>Bhū-maṇḍala</em>) → planeta esférico (<em>bhū-gola</em>) dentro de Bhārata-varṣa.</p>
    <p><strong>2.</strong> El término <em>maṇḍala</em> indica disco y el término <em>gola</em> indica esfera; confundir las escalas produce el falso choque entre «plana» y «redonda».</p>
    <p><strong>3.</strong> Viśvanātha Cakravartī Ṭhākura explica con cifras exactas cómo encaja el disco dentro de la esfera dejando margen en los bordes.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 3 -->
<section class="entry" id="e3">
  <div class="entry-kicker">Geografía sagrada · Entrada 3</div>
  <h1 class="entry-title">Dónde vivimos: Jambūdvīpa y Bhārata-varṣa</h1>
  <p class="entry-subtitle">Las nueve regiones de la isla central y por qué los semidioses desean nacer aquí</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.4.9, 5.16.7, 5.19.20–21</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Dónde está nuestro lugar dentro de Bhū-maṇḍala?</p>
        <p class="qa-a">En <strong>Bhārata-varṣa</strong>, la región meridional de Jambūdvīpa (la isla central), situada al sur de la cordillera del Himālaya.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Qué hay en los otros ocho varṣas?</p>
        <p class="qa-a">«Cielos terrenales» (<em>bhauma-svarga</em> o <em>bhoga-bhūmi</em>): vidas de miles de años, salud estable y disfrute de méritos piadosos pasados.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué es especial Bhārata-varṣa?</p>
        <p class="qa-a">Es el único <em>karma-kṣetra</em> (campo de acción): la vida es breve y alterna placer y dificultad, lo que impulsa a practicar <em>bhakti-yoga</em> y salir del <em>saṁsāra</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué hoy Bhārata-varṣa se refiere solo a la India?</p>
        <p class="qa-a">Śrīla Prabhupāda explica en SB 5.4.9 que antiguamente designaba todo el planeta; con el tiempo se redujo a la península india entre los Himalayas y el cabo Comorín.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig">
    {fig3}
    <figcaption><strong>Figura 3.1.</strong> Mapa cenital de Jambūdvīpa con sus nueve regiones (<em>varṣas</em>), las seis cordilleras transversales, Mālyavān al oeste, Gandhamādana al este y el monte Sumeru en el centro.</figcaption>
  </figure>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Sumeru y las nueve regiones</h2>
    <p class="first-para"><span class="dc">E</span>n el centro exacto de Jambūdvīpa se alza el monte dorado <strong>Sumeru</strong>, en la región de <em>Ilāvṛta-varṣa</em>. Actúa como eje del plano medio, con forma de pistilo de loto invertido (más ancho arriba que en la base) y <strong>100.000 <em>yojanas</em></strong> de altura total: 16.000 bajo tierra y 84.000 sobre la superficie (SB 5.16.7).</p>
    <p>Seis cordilleras horizontales (de este a oeste) y dos verticales (Mālyavān al oeste y Gandhamādana al este) dividen Jambūdvīpa en <strong>nueve <em>varṣas</em></strong>: Ilāvṛta, Kuru, Hiraṇmaya, Ramyaka, Ketumāla, Bhadrāśva, Hari-varṣa, Kimpuruṣa-varṣa y Bhārata-varṣa.</p>
    <h2>Bhoga-bhūmi frente a karma-kṣetra</h2>
    <p>Los otros ocho <em>varṣas</em> y las demás islas de Bhū-maṇḍala son <em>bhoga-bhūmi</em> (tierra de disfrute). Allí se consumen buenos méritos pasados sin que se cree fácilmente karma nuevo ni surja urgencia por liberarse del ciclo de nacimientos y muertes.</p>
    <p>Solo en <strong>Bhārata-varṣa</strong> (<em>karma-kṣetra</em>) la vida humana combina brevedad, placer y sufrimiento. En el verso anterior a la alabanza de los semidioses (SB 5.19.20), el <em>Bhāgavatam</em> precisa el método: cortar el nudo de la ignorancia mediante la asociación con devotos puros y el servicio al Señor Vāsudeva.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Una raíz gigantesca:</strong> según SB 5.16.7, de las 100.000 <em>yojanas</em> de altura de Sumeru (1.290.000 km), <strong>16.000 <em>yojanas</em> (205.000 km)</strong> están enterradas dentro de la Tierra y 84.000 (1.080.000 km) sobresalen.</li>
      <li><strong>Origen del nombre Bhārata:</strong> el planeta recibió ese nombre en honor al rey devoto Bharata, el mayor de los cien hijos de Ṛṣabhadeva (SB 5.4.9).</li>
      <li><strong>Cita de Caitanya Mahāprabhu:</strong> en ese mismo significado (SB 5.4.9), Śrīla Prabhupāda cita <em>Cc. Ādi 9.41</em> sobre hacer de la vida humana un éxito y trabajar por el beneficio de todas las personas.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«Una de esas divisiones o varṣas recibe el nombre de Ilāvṛta; está situada en el centro del verticilo del loto. En Ilāvṛta-varṣa se encuentra el monte Sumeru, que está hecho de oro. El monte Sumeru es como el pistilo del loto del sistema planetario Bhū-maṇḍala. Su altura es igual a la anchura de Jambūdvīpa, es decir, 100 000 yojanas [1 290 000 kilómetros]. De esa cifra, 16 000 yojanas [205 000 kilómetros] están dentro de la Tierra; por lo tanto, la altura de la montaña sobre la superficie de la Tierra es de 84 000 yojanas [1 080 000 kilómetros].»</p>
        <p class="cite">SB 5.16.7 · <a href="https://vedabase.cc/es/sb/5/16/7/">vedabase.cc/es/sb/5/16/7/</a></p>
      </div>
      <div class="text-quote">
        <p>«Puesto que la forma humana de vida es la posición sublime desde la que se puede alcanzar la iluminación espiritual, todos los semidioses del cielo hablan de este modo: ¡Qué afortunados son los seres humanos que han nacido en la región de Bhārata-varṣa! En el pasado deben de haber realizado austeridades y actividades piadosas, o la Suprema Personalidad de Dios en persona debe de haberse sentido complacido con ellos. De lo contrario, ¿cómo podrían ocuparse en tantas variedades de servicio devocional? En cuanto a nosotros, los semidioses, solo nos queda aspirar a nacer como seres humanos en Bhārata-varṣa y de ese modo poder realizar servicio devocional; pero esos seres humanos ya lo han logrado.»</p>
        <p class="cite">SB 5.19.21 · <a href="https://vedabase.cc/es/sb/5/19/21/">vedabase.cc/es/sb/5/19/21/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> Vivimos en Bhārata-varṣa, en el extremo sur de Jambūdvīpa, lejos del lujo estático de los otros ocho <em>varṣas</em>.</p>
    <p><strong>2.</strong> La brevedad y las dificultades de la vida aquí hacen posible practicar <em>bhakti-yoga</em>, algo que incluso los semidioses envidian sanamente.</p>
    <p><strong>3.</strong> Antiguamente todo el planeta se llamaba Bhārata-varṣa; el principio espiritual aplica hoy a cualquier ser humano.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 4 -->
<section class="entry" id="e4">
  <div class="entry-kicker">Escalas · Entrada 4</div>
  <h1 class="entry-title">Cómo están conectados los dos Himalayas</h1>
  <p class="entry-subtitle">El Himālaya cósmico de diez mil yojanas y la cordillera de la frontera norte de la India</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.4.9, 5.16.9–10, 5.17.9, 5.19.16–18 · 770705dcvrn</p>

  <figure class="hero-fig compact">
    <img src="{img_uri('ch3_himalayas.jpg')}" alt="Picos nevados del Himalaya bajo constelaciones con un río sagrado descendiendo hacia el valle">
    <figcaption>Los Himalayas terrestres: umbral visible de Bhārata-varṣa y punto de descenso de las aguas sagradas.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Son dos lugares distintos o el mismo?</p>
        <p class="qa-a">No son dos lugares ajenos, sino dos escalas (una cósmica/sutil y otra terrestre/visible) de la misma frontera geográfica sagrada.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Cómo los conecta el propio Bhāgavatam?</p>
        <p class="qa-a">Con tres puentes directos: el descenso del Ganges (<em>Alakanandā</em>) hasta Gaṅgā-sāgara y Prayāga, los ríos y montañas reales de la India (SB 5.19.16–18) y la definición actual en SB 5.4.9.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué medimos 8,85 km y no 129.000 km?</p>
        <p class="qa-a">Por dos claves complementarias: el límite de percepción tridimensional en <em>Kali-yuga</em> (SB 5.16.10) y la proyección entre escalas de mapas purāṇicos.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Se puede verificar con instrumentos humanos?</p>
        <p class="qa-a">Śrīla Prabhupāda responde en SB 5.16.10 que nuestro conocimiento experimental no puede certificar ni refutar las medidas dadas por Śukadeva Gosvāmī.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">El contraste de escala</h2>
    <p class="first-para"><span class="dc">E</span>n el <em>Bhāgavata Purāṇa</em> (SB 5.16.9), al sur de Ilāvṛta-varṣa se extienden de este a oeste tres grandes cordilleras: <strong>Niṣadha, Hemakūṭa e Himālaya</strong>. Cada una mide <strong>10.000 <em>yojanas</em></strong> (~80.000 millas / ~129.000 km de altura, unas diez veces el diámetro de la Tierra) y delimita Hari-varṣa, Kimpuruṣa-varṣa y Bhārata-varṣa.</p>
    <p>En la geografía física actual, los Himalayas de la frontera norte de la India tienen unos <strong>2.400 km de longitud</strong> y una altura máxima de <strong>8,85 km</strong> (Everest).</p>
    <h2>Tres enlaces textuales directos</h2>
    <p>El propio <em>Bhāgavatam</em> evita tratar al Himālaya cósmico como una fábula desconectada de la India real:</p>
    <ul>
      <li><strong>El curso del Ganges (SB 5.17.9):</strong> la rama <em>Alakanandā</em> desciende desde Brahmapurī (junto a Meru), cae sobre las cumbres de Hemakūṭa e Himakūṭa (Himālaya), cruza Bhārata-varṣa y desemboca en el océano de agua salada al sur. En el significado, Śrīla Prabhupāda identifica esa desembocadura con <strong>Gaṅgā-sāgara</strong> (bahía de Bengala) y cita <strong>Prayāga</strong> como encuentro con el Yamunā.</li>
      <li><strong>Montañas y ríos reales (SB 5.19.16–18):</strong> dentro de ese mismo Bhārata-varṣa nombra lugares trazables en cualquier mapa actual: <strong>Govardhana, Vindhya, Sahya, Citrakūṭa, Veṅkaṭa, Mahendra</strong> y ríos como <strong>Yamunā, Godāvarī, Narmadā, Kāverī, Sarayū, Sarasvatī, Brahmaputra y Sindhu</strong>.</li>
      <li><strong>Reducción histórica del término (SB 5.4.9, significado):</strong> <em>«En el momento actual, Bhārata-bhūmi, o Bhārata-varṣa, es una pequeña extensión de tierra que va desde las montañas Himalayas hasta el cabo Comorín.»</em></li>
    </ul>
    <h2>Dos claves para entender la conexión</h2>
    <h3>1. Percepción multidimensional (Śrīla Prabhupāda)</h3>
    <p>En SB 5.16.10, Śrīla Prabhupāda subraya que Bhū-maṇḍala no es solo la corteza física que miden nuestros sentidos limitados, sino un plano completo con regiones (Kimpuruṣa, Hari-varṣa, Ilāvṛta-varṣa) habitadas por seres de longevidad y percepción semidivinas. Nuestros sentidos actuales solo registran la franja terrestre de Bhārata-varṣa y sus Himalayas físicos; las 10.000 <em>yojanas</em> pertenecen al plano completo, fuera de la medición empírica ordinaria.</p>
    <h3>2. Proyección fractal / correspondencia de escalas</h3>
    <p>En los estudios de cosmología purāṇica (Sadāpūta dāsa / Richard L. Thompson), el mapa de Jambūdvīpa y el mapa de la India se reflejan en escalas distintas, como una proyección del plano mayor sobre el menor. Así, los Himalayas de la frontera india (con sitios sagrados como <strong>Badarikāśrama, Gaṅgotrī y Kailāsa</strong>) actúan como contraparte física local y umbral visible de la barrera cósmica que separa el plano humano de los <em>varṣas</em> celestiales al norte.</p>
  </div>

  <figure class="svg-fig compact">
    {fig4}
    <figcaption><strong>Figura 4.1.</strong> Conexión entre el Himālaya cósmico de Jambūdvīpa (arriba) y los Himalayas terrestres de la frontera india (abajo), unidos por el descenso de la rama Alakanandā del Ganges hacia Gaṅgā-sāgara.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Observación aérea en 1977 (770705dcvrn):</strong> al discutir el Himalaya en Vṛndāvana el 5 de julio de 1977, Śrīla Prabhupāda señaló que los aviones comerciales vuelan a 30.000–40.000 pies y aun así evitan cruzar directamente las zonas más altas del Himalaya debido a las turbulencias y accidentes.</li>
      <li><strong>Proporción exacta 1 a 10:</strong> el Himālaya cósmico mide 10.000 <em>yojanas</em> de altura, exactamente una décima parte de las 100.000 <em>yojanas</em> del monte central Sumeru.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«De la misma manera, al sur de Ilāvṛta-varṣa hay tres montañas que se extienden de este a oeste y que, de norte a sur, reciben los nombres de Niṣadha, Hemakūṭa e Himālaya. Cada una de ellas mide 10 000 yojanas [129 000 kilómetros] de altura. Marcan los límites de los tres varṣas denominados Hari-varṣa, Kimpuruṣa-varṣa y Bhārata-varṣa [India].»</p>
        <p class="cite">SB 5.16.9 · <a href="https://vedabase.cc/es/sb/5/16/9/">vedabase.cc/es/sb/5/16/9/</a></p>
      </div>
      <div class="text-quote">
        <p>«Las dimensiones que se han dado en estos versos, como 10 000 y 100 000 <em>yojanas,</em> deben considerarse correctas, pues proceden de Śukadeva Gosvāmī. Con nuestro conocimiento experimental no podemos certificar ni desmentir las afirmaciones del <em>Śrīmad-Bhāgavatam.</em> Simplemente debemos escuchar esas afirmaciones de labios de las autoridades.»</p>
        <p class="cite">SB 5.16.10, significado · <a href="https://vedabase.cc/es/sb/5/16/10/">vedabase.cc/es/sb/5/16/10/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> El propio texto enlaza el Himālaya cósmico con la India real mediante el Ganges (<em>Alakanandā</em> hasta Gaṅgā-sāgara), ríos y montañas reales (SB 5.19.16–18) y SB 5.4.9.</p>
    <p><strong>2.</strong> La diferencia de tamaño (129.000 km frente a 8,85 km) responde al límite de percepción multidimensional en <em>Kali-yuga</em> y a la proyección entre escalas.</p>
    <p><strong>3.</strong> Los Himalayas físicos son la manifestación terrestre y visible (y el umbral sagrado) de la cordillera cósmica del Canto 5.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 5 -->
<section class="entry" id="e5">
  <div class="entry-kicker">Aguas, polos e inclinación · Entrada 5</div>
  <h1 class="entry-title">Ananta Śeṣa, las dos aguas, polos e inclinación</h1>
  <p class="entry-subtitle">Qué océano rodea Jambūdvīpa, cómo sostiene Śeṣa el cosmos y por qué hay seis meses de sol polar</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.20.2, 5.21.4, 5.21.8–9, 5.24.7, 5.25.1–2 · Sūrya-siddhānta</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Flota la Tierra cerca del agua cósmica?</p>
        <p class="qa-a">Flota en el espacio por la energía del Señor (BG 15.13), pero hay dos aguas distintas: el océano salado <em>Lavaṇodadhi</em> en el plano medio y el Océano Garbhodaka 100.000 <em>yojanas</em> más abajo.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Ananta Śeṣa sostiene a Bhū-maṇḍala directamente o flota sobre Él?</p>
        <p class="qa-a">Ambas cosas, porque Su sostén es energético (<em>Saṅkarṣaṇa</em>), no mecánico como una mesa: SB 5.25.1 Lo sitúa 30.000 <em>yojanas</em> bajo Pātāla, y SB 5.25.2 dice que todo descansa sobre una sola capucha.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿No les llega el Sol a los polos porque la Tierra no se mueve?</p>
        <p class="qa-a">No. A ambos polos SÍ les llega el Sol durante seis meses seguidos, seguidos de seis meses de noche. La causa es la inclinación relativa de ~23,5°.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Está inclinada bhū-gola?</p>
        <p class="qa-a">El ángulo entre el ecuador y el recorrido anual del Sol es siempre ~23,5°. Si pones el eje vertical se inclina el Sol; si pones la eclíptica horizontal se inclina la Tierra.</p>
      </div>
    </div>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 24%">Océano</th>
        <th style="width: 38%">Ubicación en el Canto 5</th>
        <th style="width: 38%">Función cósmica</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Lavaṇodadhi</strong><br>(agua salada)</td>
        <td>En el mismo plano de Bhū-maṇḍala, rodeando Jambūdvīpa (SB 5.20.2).</td>
        <td>Primero de los siete océanos concéntricos que separan las islas del disco medio.</td>
      </tr>
      <tr>
        <td><strong>Océano Garbhodaka</strong></td>
        <td>En el fondo del universo, debajo de Naraka y Ananta Śeṣa (30.000 <em>yojanas</em> bajo Pātāla, SB 5.25.1).</td>
        <td>Aguas cósmicas sobre las cuales descansa Garbhodakaśāyī Viṣṇu y de donde Varāhadeva rescató la Tierra.</td>
      </tr>
    </tbody>
  </table>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Las distancias bajo Bhū-maṇḍala</h2>
    <p class="first-para"><span class="dc">C</span>uando se habla de «el agua cercana a la Tierra», conviene separar <em>Lavaṇodadhi</em> (que rodea Jambūdvīpa en el mismo plano) del <strong>Océano Garbhodaka</strong> (en el fondo del huevo cósmico). Entre Bhū-maṇḍala y Pātāla hay siete planos subterráneos separados por 10.000 <em>yojanas</em> cada uno (70.000 <em>yojanas</em> ≈ 560.000 millas, SB 5.24.7), y <strong>30.000 <em>yojanas</em> (~240.000 millas) debajo de Pātāla</strong> reside Ananta Śeṣa sobre Garbhodaka (SB 5.25.1).</p>
    <p>Ananta Śeṣa no funciona como un pilar de piedra bajo un techo: es <em>Saṅkarṣaṇa</em> («el que atrae y mantiene todo unido»). Con Su potencia sostiene directamente los siete planos inferiores y Bhū-maṇḍala, de modo que flotan estables sobre Él sin desplomarse.</p>
    <h2>Por qué los polos son fríos</h2>
    <p>Tanto el Polo Norte como el Polo Sur disfrutan de <strong>seis meses continuos de sol</strong> y <strong>seis meses de oscuridad</strong>. Son helados porque durante su verano polar el Sol gira muy bajo, casi rasando el horizonte: sus rayos llegan oblicuos y reparten poco calor por metro cuadrado.</p>
    <p>Esto responde a la oscilación anual entre el norte (<em>uttarāyaṇa</em>, de diciembre a junio) y el sur (<em>dakṣiṇāyana</em>, de junio a diciembre) descrita en SB 5.21.4. En la descripción de Meru (SB 5.21.8–9) se añade la simetría geométrica de la luz: donde es amanecer, en el lado opuesto es atardecer; donde es mediodía, en el extremo opuesto es medianoche.</p>
    <h2>Dos formas de dibujar los 23,5°</h2>
    <p>En el <em>Śrīmad-Bhāgavatam</em> y el <em>Sūrya-siddhānta</em>, el eje Meru-Dhruvaloka se coloca vertical y se inclina el plano del recorrido anual solar (24° en tablas clásicas). En la astronomía moderna se coloca horizontal la eclíptica y entonces el eje terrestre aparece inclinado <strong>23,44°</strong>. Es el mismo ángulo relativo visto desde dos marcos.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>El día de los semidioses:</strong> en la tradición purāṇica y el <em>Sūrya-siddhānta</em>, los seis meses de luz solar continua y los seis de noche en el Polo Norte (eje de Meru) equivalen exactamente a un día y una noche de los semidioses.</li>
      <li><strong>Una semilla de mostaza:</strong> en sánscrito, SB 5.25.2 usa la expresión <em>ekasminn eva śīrṣaṇi dhriyamāṇam</em>: todo <em>kṣiti-maṇḍalam</em> sostenido sobre una sola de las miles de capuchas de Ananta Śeṣa como una semilla de mostaza blanca.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«Cuando el Sol pasa por Meṣa [Aries] y Tulā [Libra], el día y la noche tienen la misma duración. Cuando pasa por los cinco signos encabezados por Vṛṣabha [Tauro], la duración de los días aumenta [hasta Cáncer], y luego poco a poco va disminuyendo media hora al mes, hasta que el día y la noche vuelven a ser iguales [en Libra].»</p>
        <p class="cite">SB 5.21.4 · <a href="https://vedabase.cc/es/sb/5/21/4/">vedabase.cc/es/sb/5/21/4/</a></p>
      </div>
      <div class="text-quote">
        <p>«Śukadeva Gosvāmī continuó: Este gran universo, que reposa sobre una de las miles de capuchas del Señor Anantadeva, es como una semilla de mostaza blanca. Comparado con la capucha del Señor Ananta, su tamaño es infinitesimal.»</p>
        <p class="cite">SB 5.25.2 · <a href="https://vedabase.cc/es/sb/5/25/2/">vedabase.cc/es/sb/5/25/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> No confundas <em>Lavaṇodadhi</em> (plano medio) con el Océano Garbhodaka (100.000 <em>yojanas</em> abajo, junto a Ananta Śeṣa).</p>
    <p><strong>2.</strong> Ananta Śeṣa sostiene todo el sistema con Su energía (<em>Saṅkarṣaṇa</em>), no como un soporte mecánico.</p>
    <p><strong>3.</strong> Los seis meses de día y noche polar no se deben a que la Tierra esté quieta, sino a la inclinación relativa de ~23,5° entre ecuador y recorrido solar.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 6 -->
<section class="entry" id="e6">
  <div class="entry-kicker">Astronomía · Entrada 6</div>
  <h1 class="entry-title">¿Gira la Tierra o gira el cielo?</h1>
  <p class="entry-subtitle">Kāla-cakra, Dhruvaloka, marcos de referencia y los movimientos lentos compatibles</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 5.21.12, 5.22.2, 5.23.2–3 · Āryabhaṭīya · Sūrya-siddhānta</p>

  <figure class="hero-fig">
    <img src="{img_uri('ch5_chariot_sky.jpg')}" alt="Rueda celestial con anillos de astrolabio girando alrededor de una estrella polar central sobre montañas">
    <figcaption>Kāla-cakra, la rueda del tiempo: anillos celestiales girando en torno a Dhruvaloka, la Estrella Polar.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Gira la Tierra a miles de km/h según el Bhāgavatam?</p>
        <p class="qa-a">No. En el Canto 5, Bhū-maṇḍala permanece fijo y las luminarias giran en torno a Dhruvaloka impulsadas por <em>kāla</em> y el viento cósmico (<em>vāyu</em>).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Pueden girar la Tierra y el cielo a la vez cada 24 h?</p>
        <p class="qa-a">No como dos giros independientes de 24 h: se sumarían (días de 12 h) o se cancelarían (un lado siempre de día y otro siempre de noche).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Es posible un movimiento ínfimo de la Tierra?</p>
        <p class="qa-a">Sí. Existen movimientos sumamente lentos que no alteran el ciclo diario, como la precesión de ~25.772 años reconocida también en el <em>Jyotiṣa</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué la física asigna el giro diario a la Tierra?</p>
        <p class="qa-a">Por mediciones hechas sobre la propia superficie sin mirar al cielo: el péndulo de Foucault, los giroscopios láser y el efecto Coriolis (15°/hora).</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Velocidades en ambos modelos</h2>
    <p class="first-para"><span class="dc">L</span>a física moderna asigna a la Tierra una rotación de <strong>~1.670 km/h en el ecuador</strong> (una vuelta cada 23 h 56 min) y una órbita solar de más de 107.000 km/h. El Canto 5 fija Bhū-maṇḍala y atribuye la velocidad al carro solar sobre Mānasottara: <strong>3.400.800 <em>yojanas</em></strong> (~27,2 millones de millas / ~43,8 millones de km) cada <em>muhūrta</em> de 48 minutos (SB 5.21.12).</p>
    <p>Para explicar el movimiento diario y el avance anual entre constelaciones, Śukadeva Gosvāmī recurre a dos imágenes: hormigas caminando sobre una rueda de alfarero (SB 5.22.2) y bueyes atados a un poste central para trillar arroz (SB 5.23.3).</p>
    <h2>Dos corrientes dentro del Jyotiṣa clásico</h2>
    <ul>
      <li><strong>Línea mayoritaria (<em>Sūrya-siddhānta</em>, Bhāskarācārya):</strong> mantiene la Tierra esférica quieta y hace girar las estrellas y el Sol por acción del viento cósmico (<em>pravaha-vāyu</em>), en sintonía con el <em>Bhāgavatam</em>.</li>
      <li><strong>Āryabhaṭa (s. V d. C., <em>Āryabhaṭīya</em>):</strong> propuso que la Tierra esférica rota sobre su eje cada día, comparando el efecto con quien viaja en un barco y ve retroceder los árboles quietos de la orilla.</li>
    </ul>
    <h2>Marcos de referencia y movimientos lentos</h2>
    <p>En física, el marco geocéntrico (suelo fijo, cielo girando) y el marco inercial (Tierra rotando) describen el mismo giro relativo de 15°/hora desde dos puntos de vista. Las pruebas terrestres (Foucault, giroscopios láser y Coriolis) llevan a la física moderna a atribuirlo al marco inercial.</p>
    <p>En paralelo coexisten tres movimientos muy lentos o ínfimos:</p>
    <ul>
      <li><strong>Precesión (<em>ayana-calana</em>):</strong> bamboleo del eje que tarda ~<strong>25.772 años</strong> (~50″ de arco/año; ~1° en toda una vida humana). Origina el <em>ayanāṁśa</em> entre el zodíaco sideral védico y el tropical.</li>
      <li><strong>Nutación y oscilación de Chandler:</strong> micro-oscilaciones del eje de unos segundos de arco o pocos metros en la superficie.</li>
      <li><strong>Deriva continental:</strong> pocos centímetros por año.</li>
    </ul>
  </div>

  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Figura 5.1.</strong> Comparación de los dos marcos de referencia para el mismo giro relativo diario y el mismo ángulo de ~23,5° entre el ecuador y el recorrido solar.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Más de mil años antes de Copérnico:</strong> Āryabhaṭa formuló la rotación diaria de la Tierra esférica en el siglo V d. C. usando la metáfora de una barca que avanza por un río.</li>
      <li><strong>Sin mirar las estrellas:</strong> los huracanes giran en sentidos opuestos en el hemisferio norte y en el sur por el efecto Coriolis, que mide directamente esa velocidad angular de 15° por hora.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>«Establecida por la suprema voluntad de la Suprema Personalidad de Dios, la Estrella Polar, el planeta de Mahārāja Dhruva, brilla constantemente como pivote central en torno al que giran todas las estrellas y planetas. El muy poderoso factor tiempo, que es invisible y jamás duerme, hace que esos astros giren sin cesar en torno a ella.»</p>
        <p class="cite">Śrīmad-Bhāgavatam 5.23.2 · <a href="https://vedabase.cc/es/sb/5/23/2/">vedabase.cc/es/sb/5/23/2/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> No pueden sumarse dos giros diarios de 24 h; el <em>Bhāgavatam</em> y la astronomía moderna eligen marcos distintos para el mismo giro relativo.</p>
    <p><strong>2.</strong> Un movimiento terrestre muy lento sí coexiste sin contradicción: la precesión de ~25.772 años (<em>ayana-calana</em>).</p>
    <p><strong>3.</strong> Foucault, los giroscopios láser y el efecto Coriolis son las mediciones locales que sustentan los 15°/hora de rotación terrestre en la física actual.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 7 -->
<section class="entry" id="e7">
  <div class="entry-kicker">Física y śāstra · Entrada 7</div>
  <h1 class="entry-title">Australia, gravedad, aire y densidad</h1>
  <p class="entry-subtitle">Por qué nadie se cae en el hemisferio sur, qué es ākarṣaṇa-śakti y dónde fallan la mandarina y el vaso</p>
  <p class="entry-meta">Bhagavad-gītā 15.13 · Śrīmad-Bhāgavatam 5.23.3 · Siddhānta-śiromaṇi (s. XII)</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">Si no existiera la «ley de la gravedad», ¿cómo no se caen en Australia?</p>
        <p class="qa-a">En una esfera rodeada de espacio no existe un «abajo» cósmico. «Abajo» es siempre hacia el centro de la Tierra por la atracción que Bhāskarācārya llamó <em>ākarṣaṇa-śakti</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Niega Śrīla Prabhupāda que las cosas caigan al suelo?</p>
        <p class="qa-a">No. En SB 5.23.3 rechaza atribuir el orden de los astros a una ley impersonal ciega sin Dios, no el hecho de que una piedra caiga en Sídney o en Madrid.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Es «solo densidad» lo mismo que ākarṣaṇa-śakti?</p>
        <p class="qa-a">No, es lo opuesto. <em>Ākarṣaṇa</em> significa «atracción» hacia el centro (equivalente clásico de la gravedad), no flotabilidad por densidad.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿La mandarina, la mariposa o el vaso refutan la gravedad?</p>
        <p class="qa-a">No. La densidad (g/cm³) no tiene dirección: sin una fuerza que tire hacia abajo, ni la mandarina ni la torre de líquidos saben dónde está el fondo.</p>
      </div>
    </div>
  </div>

  <figure class="svg-fig compact">
    {fig6}
    <figcaption><strong>Figura 6.1.</strong> Sobre una esfera rodeada de espacio por todos lados, «abajo» apunta siempre hacia el centro (<em>ākarṣaṇa-śakti</em>) y «arriba» hacia el cielo abierto.</figcaption>
  </figure>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Australia y Bhāskarācārya</h2>
    <p class="first-para"><span class="dc">S</span>iglos antes de Newton, los astrónomos védicos clásicos (<em>Sūrya-siddhānta</em> y el <em>Siddhānta-śiromaṇi</em> de Bhāskarācārya, siglo XII) respondieron cómo se sostienen los habitantes del lado opuesto de la esfera (<em>bhū-gola</em>): la Tierra posee <strong><em>ākarṣaṇa-śakti</em></strong> («potencia de atracción», misma raíz sánscrita que <em>Saṅkarṣaṇa</em> y <em>Kṛṣṇa</em>) hacia su propio centro. Por eso en Australia sienten el suelo bajo los pies y el cielo encima.</p>
    <h2>Gravedad ciega frente a energía personal</h2>
    <p>Al criticar «la ley de la gravedad» en SB 5.23.3, Śrīla Prabhupāda apunta contra el materialismo impersonal. El <em>Bhāgavatam</em> y el <em>Gītā</em> (BG 15.13) no enseñan la tesis moderna de «solo densidad»: enseñan que los planetas flotan gracias a la energía personal de Kṛṣṇa actuando mediante el aire (<em>vāyu</em>), el tiempo (<em>kāla</em>) y el karma, como nubes cargadas de toneladas de agua o grandes águilas <em>śyena</em>.</p>
    <h2>Mandarinas y mariposas</h2>
    <ul>
      <li><strong>La mandarina en el agua:</strong> con cáscara flota porque la piel porosa retiene aire y su densidad media es menor que la del agua; pelada se hunde. Sin una fuerza descendente previa no actúa el principio de Arquímedes, porque la densidad no señala hacia dónde está «abajo».</li>
      <li><strong>Las mariposas:</strong> la atracción depende de la masa de cada objeto. Sobre un océano de billones de toneladas el tirón total es enorme; sobre una mariposa de medio gramo equivale a medio gramo. Sus alas la vencen empujando el aire (el mismo control aerodinámico citado en SB 5.23.3).</li>
    </ul>
    <h2>El vaso con capas (torre de densidades)</h2>
    <p>En el experimento clásico se vierten miel, jabón líquido, agua, aceite y alcohol, y se dejan caer un tornillo, una uva, un tapón de plástico y un corcho. La pregunta clave es simple: <strong>¿por qué la miel va al fondo y el alcohol arriba, y no hacia una pared lateral?</strong> Bajo la atracción hacia abajo, 1 cm³ de miel pesa más que 1 cm³ de aceite, así que la miel desplaza al aceite hacia arriba.</p>
    <p>Dos pruebas directas lo confirman: en una <strong>centrifugadora horizontal</strong>, la miel deja de ir «abajo» y viaja <strong>hacia el borde exterior</strong>; en <strong>caída libre</strong> (vuelo parabólico u órbita), los líquidos conservan su densidad pero <strong>dejan de separarse en capas verticales</strong> y flotan en esferas.</p>
  </div>

  <figure class="svg-fig compact">
    {fig7}
    <figcaption><strong>Figura 7.1.</strong> La misma torre de líquidos en tres condiciones: (1) bajo atracción hacia abajo, (2) girando en centrifugadora horizontal y (3) en caída libre sin fuerza neta vertical.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Cuerpo vivo frente a cuerpo muerto (BG 15.13, sig.):</strong> Śrīla Prabhupāda pone el ejemplo cotidiano de que un ser vivo puede flotar en el agua mientras conserva el alma en el cuerpo, pero al morir se hunde de inmediato (hasta que la descomposición genera gases).</li>
      <li><strong>Aviones modernos en SB 5.23.3:</strong> en el mismo significado sobre cómo flotan los astros mediante el control del aire, Śrīla Prabhupāda compara el principio con los aviones Boeing que se sostienen a gran altura ajustando el flujo del aire.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«Yo entro en cada planeta y mediante Mi energía ellos permanecen en órbita. Yo Me convierto en la luna y de tal modo proveo el jugo vital a todos los vegetales.»</p>
        <p class="cite">Bhagavad-gītā Tal Como Es 15.13 · <a href="https://vedabase.cc/es/bg/15/13/">vedabase.cc/es/bg/15/13/</a></p>
      </div>
      <div class="text-quote">
        <p>«En este verso se responde también a la pregunta de por qué flotan las estrellas y los planetas. No se debe a la ley de la gravedad, sino a la influencia del aire. Es esa influencia lo que permite que las nubes, enormes y pesadas, floten en el aire, y que las grandes águilas vuelen por el cielo.»</p>
        <p class="cite">SB 5.23.3, significado · <a href="https://vedabase.cc/es/sb/5/23/3/">vedabase.cc/es/sb/5/23/3/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> La densidad decide el orden en la fila; la atracción (gravedad o <em>ākarṣaṇa-śakti</em>) decide hacia dónde apunta la fila.</p>
    <p><strong>2.</strong> En Australia nadie está boca abajo porque en una esfera «abajo» apunta siempre hacia el centro terrestre.</p>
    <p><strong>3.</strong> El <em>Bhāgavatam</em> no sustituye la gravedad por «solo densidad»; sitúa la energía personal de Kṛṣṇa detrás de toda atracción y sostén.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 8 -->
<section class="entry" id="e8">
  <div class="entry-kicker">Método y autoridad · Entrada 8</div>
  <h1 class="entry-title">La postura de Śrīla Prabhupāda</h1>
  <p class="entry-subtitle">Más allá de «plana o redonda»: acintya, crítica al cientificismo y diálogos de 1977</p>
  <p class="entry-meta">Conversación en Vṛndāvana, 5 de julio de 1977 (770705dcvrn) · SB 5.16.1, 5.20.38</p>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Defendió Prabhupāda la Tierra plana o el globo?</p>
        <p class="qa-a">Ninguna de las dos etiquetas modernas. Se atuvo a <em>Bhū-maṇḍala</em>, el disco escalonado del Quinto Canto descrito por Śukadeva Gosvāmī.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Por qué desconfiaba de las teorías científicas?</p>
        <p class="qa-a">Porque dependen de sentidos imperfectos y cambian cada pocos años: la ciencia dice «probablemente», mientras el <em>śāstra</em> recibido habla con autoridad.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Qué respondió en 1977 ante las aparentes paradojas?</p>
        <p class="qa-a">Que la creación del Señor es <em>acintya</em> (inconcebible) para la mente condicionada y debe recibirse desde el <em>Bhāgavatam</em>.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Rechazó citar cualquier dato moderno?</p>
        <p class="qa-a">No. En el significado de SB 5.16.1 usó los 150 millones de km de la luz solar como referencia ilustrativa para el radio de Bhū-maṇḍala.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">La falsa dicotomía</h2>
    <p class="first-para"><span class="dc">L</span>a postura de Śrīla Prabhupāda sobre la forma de la Tierra no cabe en el debate moderno «Tierra plana frente a globo». En sus libros y conversaciones rechazó tanto la cosmografía materialista occidental (una pequeña esfera girando a ciegas sin dirección divina) como la especulación sentimental. Su referencia fue siempre <strong>Bhū-maṇḍala</strong>: un vasto disco con islas y océanos concéntricos de 500 millones de <em>yojanas</em> en torno al monte Sumeru (125 millones hasta Lokāloka en SB 5.20.38).</p>
    <p>Cuando un dato moderno servía para aproximar una escala sin contradecir el principio espiritual, lo citó con pragmatismo: así ocurre en SB 5.16.1, donde toma los 93 millones de millas (150 millones de km) de distancia de la luz solar como radio referencial de Bhū-maṇḍala.</p>
    <h2>Kūpa-maṇḍūka-nyāya y certeza del śāstra</h2>
    <p>En la conversación de Vṛndāvana del 5 de julio de 1977 (<em>770705dcvrn</em>), Śrīla Prabhupāda recurrió a la lógica <em>kūpa-maṇḍūka-nyāya</em> (la rana en el pozo): quien solo conoce un charco pretende medir con él el océano Pacífico o el Atlántico. Señaló que antes los científicos decían que la Tierra era plana, luego redonda, y en el futuro volverán a cambiar.</p>
    <p>Por eso distinguió entre la palabra «probablemente» del empirismo humano y la certeza recibida en sucesión discipular desde Śukadeva Gosvāmī y Śrīla Viśvanātha Cakravartī Ṭhākura.</p>
    <h2>Acintya y los debates de 1977 en Vṛndāvana</h2>
    <p>En los últimos meses de su <em>līlā</em> manifiesto en 1977, discípulos como Bhakti-prema, Tamāla Kṛṣṇa y Yaśodā-nandana trabajaban en el diseño del futuro Planetario Védico y preguntaron cómo explicar los viajes entre Los Ángeles y Japón dentro de un mapa muchísimo mayor. Śrīla Prabhupāda citó <em>acintyāḥ khalu ye bhāvā na tāṁs tarkeṇa yojayet</em> (<em>Mahābhārata, Bhīṣma-parva</em> 5.22: «no intentes someter a la lógica lo que es inconcebible») y les instó a estudiar el Quinto Canto con humildad, reconociendo los límites de la percepción humana.</p>
  </div>

  <figure class="svg-fig compact">
    {fig8}
    <figcaption><strong>Figura 8.1.</strong> Contraste entre el debate polarizado moderno (enmarcado en la lógica de la rana en el pozo) y el método de Śrīla Prabhupāda: autoridad del <em>śāstra</em>, <em>Bhū-maṇḍala</em> y el principio de <em>acintya</em>.</figcaption>
  </figure>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>La parábola del zapatero y el fruto de baniano (770705dcvrn):</strong> cuando Nārada contó que el Señor pasaba un elefante por el ojo de una aguja, el erudito escéptico se rió. El zapatero devoto lo creyó de inmediato señalando el fruto diminuto del baniano bajo el que cosía: dentro caben cientos de semillas, y cada semilla contiene un árbol gigante.</li>
      <li><strong>Rigor documental:</strong> las cinco citas siguientes son palabras documentadas de Śrīla Prabhupāda (1944–1977). Nunca se incluyen en este libro reconstrucciones imaginarias ni frases atribuidas sin fuente verificable.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc</div>
    <div class="texts-cols">
      <div class="text-quote">
        <p>«Sabios eruditos libres del error, la ilusión y la tendencia a engañar, han descrito de este modo los sistemas planetarios, indicando sus respectivas características, medidas y posición. Después de mucha reflexión, su conclusión ha sido que la distancia entre Sumeru y la montaña Lokāloka es un cuarto del diámetro del universo, o, en otras palabras, 125 000 000 yojanas [mil seiscientos millones de kilómetros].»</p>
        <p class="cite">SB 5.20.38 · <a href="https://vedabase.cc/es/sb/5/20/38/">vedabase.cc/es/sb/5/20/38/</a></p>
      </div>
      <div class="text-quote">
        <p>«En este verso se explica que el sistema planetario conocido como Bhū-maṇḍala se extiende hasta los límites alcanzados por la luz del Sol. Según la ciencia moderna, la luz del Sol llega a la Tierra desde una distancia de 150 000 000 de kilómetros. Ateniéndonos a esa información actual, esos 150 000 000 de kilómetros pueden considerarse el radio de Bhū-maṇḍala.»</p>
        <p class="cite">SB 5.16.1, significado · <a href="https://vedabase.cc/es/sb/5/16/1/">vedabase.cc/es/sb/5/16/1/</a></p>
      </div>
      <div class="text-quote">
        <p>«Antes tenían la impresión de que el mundo es plano. Y ahora dicen que es redondo. Así que, ¿qué dirán dentro de unos pocos años?»</p>
        <p class="cite">Conversación, 5 jul 1977 (trad. fiel) · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></p>
      </div>
      <div class="text-quote">
        <p>Bhakti-prema: «¿Todo lo que hemos concebido está equivocado?»<br>Śrīla Prabhupāda: «Todo lo que habéis concebido está equivocado.»<br>Bhakti-prema: «Sí. Muy buen punto.»<br>Śrīla Prabhupāda: «Sí. Por lo tanto, inconcebible.»</p>
        <p class="cite">Conversación, 5 jul 1977 (trad. fiel) · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></p>
      </div>
      <div class="text-quote">
        <p>«Cierta porción de la Tierra es plana. Cuando te paras en cualquier lugar la ves plana, así que para nosotros hasta cierto punto parece plana, pero es redonda. Simplemente mantén la fe de que todo lo que describimos es un hecho. Después de todo, somos criaturas insignificantes en el universo; así que, tanto si tomas a los científicos modernos como a Śukadeva Gosvāmī, es inconcebible.»</p>
        <p class="cite">Carta a Mādhava, Vṛndāvana, 3 oct 1976 (trad. fiel) · <a href="https://vedabase.cc/en/library/letters/letter-to-madhava-4/">letter-to-madhava-4</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas</div>
    <p><strong>1.</strong> Śrīla Prabhupāda no redujo el Quinto Canto a «Tierra plana» ni a «globo»; sostuvo la primacía de <em>Bhū-maṇḍala</em> según el <em>śāstra</em>.</p>
    <p><strong>2.</strong> Ante las aparentes paradojas del Planetario Védico en 1977, enseñó el principio de <em>acintya</em>: la creación rebasa la lógica limitada.</p>
    <p><strong>3.</strong> Usó cifras modernas como referencia puntual (SB 5.16.1), pero sin colocar el empirismo por encima de Śukadeva Gosvāmī.</p>
  </div>

  {ORNAMENT}
</section>

<!-- ENTRADA 9 -->
<section class="entry" id="e9">
  <div class="entry-kicker">Horizonte espiritual · Entrada 9</div>
  <h1 class="entry-title">Más allá del huevo cósmico</h1>
  <p class="entry-subtitle">Las siete cubiertas, el Océano Causal, el Brahmajyoti y Goloka Vṛndāvana</p>
  <p class="entry-meta">Śrīmad-Bhāgavatam 3.13.34 · vedabase.cc/es</p>

  <figure class="hero-fig compact">
    <img src="{img_uri('ch8_beyond_universe.jpg')}" alt="Cubiertas cósmicas concéntricas abriéndose hacia una luz dorada infinita con lotos distantes">
    <figcaption>Las siete envolturas del universo abriéndose hacia la luz eterna del mundo espiritual.</figcaption>
  </figure>

  <div class="qa-band">
    <div class="band-label">Preguntas y respuestas</div>
    <div class="qa-cols">
      <div class="qa-item">
        <p class="qa-q">¿Qué hay fuera de nuestro universo esférico?</p>
        <p class="qa-a">Siete cubiertas materiales cuyo espesor se multiplica de diez en diez, y más allá el Océano Causal (<em>Kāraṇodaka</em>), donde reposa Mahā-Viṣṇu.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Existe solo un universo como el nuestro?</p>
        <p class="qa-a">No. De los poros de Mahā-Viṣṇu brotan innumerables universos, cada uno con su propio Brahmā, su Bhū-maṇḍala y sus catorce planos.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">¿Cuál es el destino último que señala el Bhāgavatam?</p>
        <p class="qa-a">Los planetas eternos de <em>Vaikuṇṭha</em> y, en el centro, <em>Goloka Vṛndāvana</em>, la morada personal de Śrī Kṛṣṇa, más allá del <em>Brahmajyoti</em>.</p>
      </div>
    </div>
  </div>

  <div class="section-bar">Más detalles</div>
  <div class="two-col">
    <h2 class="first-h2">Las siete cubiertas y Mahā-Viṣṇu</h2>
    <p class="first-para"><span class="dc">E</span>l <em>Śrīmad-Bhāgavatam</em> describe los catorce planos, el disco de Bhū-maṇḍala y las montañas de cien mil kilómetros con un objetivo práctico: ubicar al lector dentro del conjunto mayor y evitar que tome su entorno inmediato como la totalidad.</p>
    <p>Cada universo esférico está encerrado por siete capas sucesivas: <strong>tierra, agua, fuego, aire, éter, ego falso y energía material total (<em>mahat-tattva</em>)</strong>. Cada cubierta es diez veces más gruesa que la anterior. Fuera de ellas se extiende el <strong>Océano Causal (<em>Kāraṇodaka</em>)</strong>, donde reposa Mahā-Viṣṇu generando innumerables universos desde los poros de Su cuerpo.</p>
    <h2>Vaikuṇṭha y Goloka Vṛndāvana</h2>
    <p>Más allá del Océano Causal brilla la refulgencia del <strong>Brahmajyoti</strong>, y en ella flotan los planetas eternos de <strong>Vaikuṇṭha</strong>, libres de nacimiento, enfermedad, vejez y muerte. En el centro está <strong>Goloka Vṛndāvana</strong>, la morada personal de Śrī Kṛṣṇa.</p>
    <p>El cierre vuelve al inicio de la guía: aunque nuestro cuerpo humano en Bhārata-varṣa es pequeño y breve, ofrece la posibilidad concreta de salir de las siete cubiertas mediante el servicio devocional amoroso.</p>
  </div>

  <div class="curio-box">
    <div class="curio-title">Curiosidades y datos concretos</div>
    <ul>
      <li><strong>Proporción cósmica:</strong> frente a los innumerables universos que emanan de los poros de Mahā-Viṣṇu (SB 3.13.34), tanto los 129.000 km del Himālaya cósmico como los 4.000 millones de millas de Bhū-maṇḍala resultan diminutos.</li>
    </ul>
  </div>

  <div class="texts-panel">
    <div class="texts-heading">En los textos · vedabase.cc/es</div>
    <div class="texts-single">
      <div class="text-quote">
        <p>«Todos los sabios dijeron, con gran respeto: ¡Oh, inconquistable disfrutador de todo sacrificio! ¡Toda gloria, toda victoria sean Tuyas! Te mueves en Tu forma que personifica los Vedas, y en los poros capilares de Tu cuerpo están sumergidos los océanos. Por ciertos motivos [para levantar la Tierra] ahora has adoptado la forma de un jabalí.»</p>
        <p class="cite">Śrīmad-Bhāgavatam 3.13.34 · <a href="https://vedabase.cc/es/sb/3/13/34/">vedabase.cc/es/sb/3/13/34/</a></p>
      </div>
    </div>
  </div>

  <div class="takeaway-box">
    <div class="takeaway-title">Qué te llevas (síntesis del libro)</div>
    <p><strong>1.</strong> <em>Brahmāṇḍa</em> es esférico; <em>Bhū-maṇḍala</em> es su disco plano central con catorce planos; nuestra Tierra física (<em>bhū-gola</em>) es un esferoide dentro de Bhārata-varṣa.</p>
    <p><strong>2.</strong> Los dos Himalayas están unidos por el Ganges, ríos y montañas reales, la percepción multidimensional y la escala proyectada. Como enseñó Śrīla Prabhupāda en 1977, la creación es <em>acintya</em>.</p>
    <p><strong>3.</strong> Ni la gravedad impersonal ni la «densidad sin dirección» sustituyen la causa última: todo se sostiene por la energía personal de Kṛṣṇa, cuyo mundo eterno espera más allá de las siete cubiertas.</p>
  </div>

  {ORNAMENT}
</section>

<!-- APÉNDICE -->
<section class="entry" id="apendice">
  <div class="entry-kicker">Apéndice · Consulta rápida</div>
  <h1 class="entry-title">Glosario esencial y referencias verificadas</h1>
  <p class="entry-subtitle">Dieciséis términos sánscritos clave y veinte citas con enlace directo a vedabase.cc</p>

  <div class="section-bar">Glosario breve</div>
  <div class="glossary-cols">
    <div class="glossary-item"><strong>Acintya:</strong> «inconcebible». Principio védico según el cual la potencia y estructura universal del Señor rebasan la lógica y la mente mundanas (<em>acintyāḥ khalu ye bhāvā</em>).</div>
    <div class="glossary-item"><strong>Ākarṣaṇa-śakti:</strong> «potencia de atracción». Término de Bhāskarācārya (<em>Siddhānta-śiromaṇi</em>) para la fuerza que atrae los cuerpos hacia el centro de la Tierra esférica. No es densidad.</div>
    <div class="glossary-item"><strong>Ayanāṁśa / ayana-calana:</strong> desplazamiento angular lento por la precesión de los equinoccios (~25.772 años por ciclo), que separa el zodíaco sideral védico del tropical.</div>
    <div class="glossary-item"><strong>Bhārata-varṣa:</strong> región meridional de Jambūdvīpa; único <em>karma-kṣetra</em> donde el ser humano puede practicar <em>bhakti</em> y salir del <em>saṁsāra</em>. Hoy designa a la península india.</div>
    <div class="glossary-item"><strong>Bhū-gola:</strong> literalmente «esfera terrestre» o globo. En SB 5.20.38 designa la esfera universal ligada a Bhū-maṇḍala; en el <em>Sūrya-siddhānta</em> designa nuestro planeta esférico.</div>
    <div class="glossary-item"><strong>Bhū-maṇḍala:</strong> disco circular horizontal con forma de flor de loto en el plano medio del universo, con siete islas y siete océanos hasta la montaña Lokāloka.</div>
    <div class="glossary-item"><strong>Bila-svarga:</strong> los siete sistemas planetarios subterráneos (Atala a Pātāla), opulentos e iluminados por joyas, distintos de Naraka (infierno).</div>
    <div class="glossary-item"><strong>Brahmāṇḍa:</strong> «huevo de Brahmā», el universo material esférico rodeado por siete cubiertas en el Océano Causal.</div>
    <div class="glossary-item"><strong>Dhruvaloka:</strong> planeta de Mahārāja Dhruva (la Estrella Polar), pivote fijo alrededor del cual giran las luminarias en SB 5.23.</div>
    <div class="glossary-item"><strong>Jambūdvīpa:</strong> la isla central de Bhū-maṇḍala, dividida en nueve <em>varṣas</em> con el monte dorado Sumeru en el centro.</div>
    <div class="glossary-item"><strong>Kāla-cakra:</strong> «rueda del tiempo». Estructura celeste que arrastra a las constelaciones y planetas alrededor de Dhruvaloka.</div>
    <div class="glossary-item"><strong>Kūpa-maṇḍūka-nyāya:</strong> «lógica de la rana en el pozo». Analogía sobre el error de medir todo el universo usando solo nuestra experiencia local.</div>
    <div class="glossary-item"><strong>Lokāloka:</strong> cordillera circular exterior que rodea los siete océanos y marca el límite de la luz solar (125 M <em>yojanas</em> de Sumeru).</div>
    <div class="glossary-item"><strong>Śāstra:</strong> escritura revelada recibida en sucesión discipular autoritativa, frente a la especulación basada en sentidos imperfectos.</div>
    <div class="glossary-item"><strong>Uttarāyaṇa / Dakṣiṇāyana:</strong> movimiento anual aparente del Sol hacia el norte (diciembre a junio) y hacia el sur (junio a diciembre).</div>
    <div class="glossary-item"><strong>Yojana:</strong> unidad clásica de distancia. En los libros de Śrīla Prabhupāda se traduce habitualmente como unas 8 millas (~12,9 km).</div>
  </div>

  <div class="section-bar">Tabla de referencias verificadas (vedabase.cc)</div>
  <table class="allow-break">
    <thead>
      <tr>
        <th style="width: 18%">Referencia</th>
        <th style="width: 50%">Tema tratado en esta enciclopedia</th>
        <th style="width: 32%">Enlace verificado</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>BG 15.13</strong></td><td>Kṛṣṇa sostiene los planetas en órbita con Su energía.</td><td><a href="https://vedabase.cc/es/bg/15/13/">vedabase.cc/es/bg/15/13/</a></td></tr>
      <tr><td><strong>SB 3.13.34</strong></td><td>Innumerables universos en los poros de Mahā-Viṣṇu; Varāhadeva.</td><td><a href="https://vedabase.cc/es/sb/3/13/34/">vedabase.cc/es/sb/3/13/34/</a></td></tr>
      <tr><td><strong>SB 5.4.9</strong></td><td>Reducción del término Bhārata-varṣa (Himalayas a cabo Comorín).</td><td><a href="https://vedabase.cc/es/sb/5/4/9/">vedabase.cc/es/sb/5/4/9/</a></td></tr>
      <tr><td><strong>SB 5.16.1</strong></td><td>Radio de Bhū-maṇḍala hasta los límites de la luz solar (150 M km).</td><td><a href="https://vedabase.cc/es/sb/5/16/1/">vedabase.cc/es/sb/5/16/1/</a></td></tr>
      <tr><td><strong>SB 5.16.4</strong></td><td>Límite de la especulación humana para describir el universo.</td><td><a href="https://vedabase.cc/es/sb/5/16/4/">vedabase.cc/es/sb/5/16/4/</a></td></tr>
      <tr><td><strong>SB 5.16.5</strong></td><td>Bhū-maṇḍala como loto y Jambūdvīpa circular como su hoja.</td><td><a href="https://vedabase.cc/es/sb/5/16/5/">vedabase.cc/es/sb/5/16/5/</a></td></tr>
      <tr><td><strong>SB 5.16.7</strong></td><td>Monte Sumeru en Ilāvṛta-varṣa (100.000 <em>yojanas</em> de altura).</td><td><a href="https://vedabase.cc/es/sb/5/16/7/">vedabase.cc/es/sb/5/16/7/</a></td></tr>
      <tr><td><strong>SB 5.16.9</strong></td><td>Niṣadha, Hemakūṭa e Himālaya (10.000 <em>yojanas</em> cada uno).</td><td><a href="https://vedabase.cc/es/sb/5/16/9/">vedabase.cc/es/sb/5/16/9/</a></td></tr>
      <tr><td><strong>SB 5.16.10</strong></td><td>Límite de la verificación empírica frente al <em>Bhāgavatam</em>.</td><td><a href="https://vedabase.cc/es/sb/5/16/10/">vedabase.cc/es/sb/5/16/10/</a></td></tr>
      <tr><td><strong>SB 5.17.9</strong></td><td>Rama Alakanandā del Ganges hacia Gaṅgā-sāgara y Prayāga.</td><td><a href="https://vedabase.cc/es/sb/5/17/9/">vedabase.cc/es/sb/5/17/9/</a></td></tr>
      <tr><td><strong>SB 5.19.16–18</strong></td><td>Montañas y ríos reales de la India dentro de Bhārata-varṣa.</td><td><a href="https://vedabase.cc/es/sb/5/19/16/">vedabase.cc/es/sb/5/19/16/</a></td></tr>
      <tr><td><strong>SB 5.19.20–21</strong></td><td><em>Bhakti-yoga</em> y alabanza de los semidioses a Bhārata-varṣa.</td><td><a href="https://vedabase.cc/es/sb/5/19/21/">vedabase.cc/es/sb/5/19/21/</a></td></tr>
      <tr><td><strong>SB 5.20.2</strong></td><td>Jambūdvīpa (100.000 <em>yojanas</em>), océano salado y Plakṣadvīpa.</td><td><a href="https://vedabase.cc/es/sb/5/20/2/">vedabase.cc/es/sb/5/20/2/</a></td></tr>
      <tr><td><strong>SB 5.20.35, 38</strong></td><td>Tierra dorada, Lokāloka (125 M <em>yojanas</em>) y Viśvanātha Cakravartī.</td><td><a href="https://vedabase.cc/es/sb/5/20/38/">vedabase.cc/es/sb/5/20/38/</a></td></tr>
      <tr><td><strong>SB 5.21.4, 8–9, 12</strong></td><td>Ciclo solar anual, oposición día/noche y velocidad solar.</td><td><a href="https://vedabase.cc/es/sb/5/21/4/">vedabase.cc/es/sb/5/21/4/</a></td></tr>
      <tr><td><strong>SB 5.22.2</strong></td><td>Analogía de la rueda de alfarero y las hormigas (<em>kāla-cakra</em>).</td><td><a href="https://vedabase.cc/es/sb/5/22/2/">vedabase.cc/es/sb/5/22/2/</a></td></tr>
      <tr><td><strong>SB 5.23.2–3</strong></td><td>Dhruvaloka, <em>vāyu</em>, nubes, aves, Boeing y crítica a la gravedad ciega.</td><td><a href="https://vedabase.cc/es/sb/5/23/3/">vedabase.cc/es/sb/5/23/3/</a></td></tr>
      <tr><td><strong>SB 5.24.7</strong></td><td>Los siete sistemas planetarios subterráneos (<em>bila-svarga</em>).</td><td><a href="https://vedabase.cc/es/sb/5/24/7/">vedabase.cc/es/sb/5/24/7/</a></td></tr>
      <tr><td><strong>SB 5.25.1–2</strong></td><td>Ananta Śeṣa (30.000 <em>yojanas</em> bajo Pātāla) y semilla de mostaza.</td><td><a href="https://vedabase.cc/es/sb/5/25/1/">vedabase.cc/es/sb/5/25/1/</a></td></tr>
      <tr><td><strong>770705dcvrn</strong></td><td>Conversación sobre Bhū-maṇḍala (Vṛndāvana, 5 jul 1977, orig. inglés).</td><td><a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a></td></tr>
    </tbody>
  </table>

  <p class="small-note">Fuentes complementarias citadas en contexto histórico y científico: <em>Mahābhārata</em> (<em>Bhīṣma-parva</em> 5.22), <em>Caitanya-caritāmṛta</em> (<em>Ādi-līlā</em> 9.41), <em>Sūrya-siddhānta</em> (cap. 12, <em>Bhūgolādhyāya</em>), <em>Āryabhaṭīya</em> (Āryabhaṭa, s. V), <em>Siddhānta-śiromaṇi</em> (Bhāskarācārya, s. XII) y los estudios sobre cosmología del Quinto Canto de Sadāpūta dāsa (Richard L. Thompson).</p>
</section>

</body>
</html>
"""


def main():
    html = build_html()
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {HTML_OUT} ({len(html):,} chars)")

    cleaned = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    em_hits = [ln for ln in cleaned.splitlines() if "—" in ln]
    print(f"EM_DASHES_OUTSIDE_QUOTES: {len(em_hits)}")
    for h in em_hits:
        print("  ", h.strip()[:120])

    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    banned = [
        "cabe destacar", "es importante señalar", "en definitiva", "a fin de cuentas",
        "no se trata solo de", "sumérgete", "adéntrate", "tapiz", "vertiginoso",
        "fascinante", "asombroso", "sin fisuras", "vanguardia", "sinergia",
    ]
    low = cleaned.lower()
    banned_hits = [w for w in banned if w in low]
    print(f"BANNED_CLICHE_HITS: {banned_hits}")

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
