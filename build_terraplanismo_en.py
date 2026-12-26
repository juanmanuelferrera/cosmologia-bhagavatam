#!/usr/bin/env python3
"""Build organized English compendium: 'Flat-Earth Arguments and Vedic Cosmology'."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams_en"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "terraplanismo_en.html"
PDF_OUT = ROOT / "Flat-Earth-Arguments-and-Vedic-Cosmology.pdf"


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

@page {{
  size: 160mm 230mm;
  margin: 16.5mm 15.5mm 16.5mm 15.5mm;
  background: #FFFFFF;
  @top-right {{
    content: "Flat-Earth Arguments and Vedic Cosmology";
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 7.4pt;
    font-style: italic;
    color: #82776C;
    border-bottom: 0.35pt solid #D9C08A;
    padding-bottom: 1.4mm;
    margin-bottom: 3mm;
    vertical-align: bottom;
    width: 100%;
  }}
  @bottom-center {{
    content: counter(page);
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 8.3pt;
    color: #5E5650;
  }}
}}

@page :first {{
  margin: 14mm 15.5mm 16mm 15.5mm;
  @top-right {{ content: none; border: none; }}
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
  font-size: 9.75pt;
  line-height: 1.4;
  hyphens: auto;
  -webkit-font-smoothing: antialiased;
}}

/* Title Banner */
.title-banner {{
  background: #FAF6EE;
  border-top: 1.3pt solid #A8823A;
  border-bottom: 0.9pt solid #A8823A;
  padding: 6mm 6mm 5.2mm 6mm;
  text-align: center;
  margin-bottom: 5.5mm;
}}

.banner-medallion {{
  width: 24mm;
  height: 24mm;
  border-radius: 50%;
  overflow: hidden;
  border: 0.8pt solid #A8823A;
  margin: 0 auto 3.2mm auto;
  background: #FFFFFF;
}}
.banner-medallion img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.banner-kicker {{
  font-size: 7.4pt;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6E2C10;
  margin-bottom: 1.6mm;
}}

.banner-title {{
  font-size: 19pt;
  font-weight: 600;
  line-height: 1.13;
  color: #1E1A17;
  margin: 0 0 1.4mm 0;
  hyphens: none;
}}

.banner-subtitle {{
  font-size: 10.6pt;
  font-style: italic;
  color: #5E5650;
  margin: 0 0 3mm 0;
}}

.banner-intro {{
  font-size: 9.3pt;
  line-height: 1.36;
  color: #2B2520;
  margin: 0 auto;
  max-width: 116mm;
}}

/* Compact TOC */
.toc-box {{
  background: #FAF6EE;
  border: 0.5pt solid #D9C08A;
  border-radius: 1.5mm;
  padding: 3.4mm 4.4mm 3mm 4.4mm;
  margin-bottom: 5.5mm;
  break-inside: avoid;
}}
.toc-box + .part-header {{
  break-before: page;
  page-break-before: always;
}}
.toc-heading {{
  font-size: 7.6pt;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #6E2C10;
  border-bottom: 0.4pt solid #D9C08A;
  padding-bottom: 1.2mm;
  margin: 0 0 2.2mm 0;
}}
.toc-grid {{
  width: 100%;
  border-collapse: collapse;
  font-size: 8.45pt;
  line-height: 1.3;
  hyphens: none;
}}
.toc-grid td {{
  vertical-align: top;
  padding: 0.9mm 2.2mm 0.9mm 0;
  width: 50%;
}}
.toc-part {{
  font-weight: 600;
  color: #6E2C10;
  display: block;
  margin-bottom: 0.5mm;
}}
.toc-items {{
  color: #3A322C;
  font-size: 8.05pt;
}}

/* Part Divider */
.part-header {{
  margin: 5.5mm 0 3.2mm 0;
  padding: 2mm 3.5mm;
  background: #FAF6EE;
  border-left: 2.5pt solid #6E2C10;
  border-bottom: 0.5pt solid #D9C08A;
  break-inside: avoid;
  page-break-inside: avoid;
  break-after: avoid;
  page-break-after: avoid;
}}
.part-kicker {{
  font-size: 7pt;
  font-weight: 600;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: #A8823A;
  display: block;
  margin-bottom: 0.3mm;
}}
.part-title {{
  font-size: 12.2pt;
  font-weight: 600;
  color: #6E2C10;
  margin: 0;
  hyphens: none;
}}

/* Entry Block */
.arg-block {{
  margin: 0 0 4.5mm 0;
  padding-bottom: 3.1mm;
  border-bottom: 0.35pt solid #E3D6BC;
  break-inside: auto;
}}

.arg-header {{
  display: flex;
  align-items: baseline;
  gap: 2.4mm;
  margin: 0 0 1.6mm 0;
  break-inside: avoid;
  page-break-inside: avoid;
  break-after: avoid;
  page-break-after: avoid;
}}

.arg-num {{
  font-size: 8.2pt;
  font-weight: 600;
  color: #FFFFFF;
  background: #6E2C10;
  border-radius: 1mm;
  padding: 0.45mm 1.7mm;
  letter-spacing: 0.04em;
  flex-shrink: 0;
  line-height: 1.2;
}}

.arg-title {{
  font-size: 10.6pt;
  font-weight: 600;
  color: #1E1A17;
  line-height: 1.22;
  margin: 0;
  hyphens: none;
}}

.field-label {{
  font-size: 7.2pt;
  font-weight: 600;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: #3B5B6D;
  margin-right: 1mm;
}}

.arg-claim {{
  background: #F4F7F9;
  border-left: 1.6pt solid #3B5B6D;
  padding: 1.6mm 3mm;
  margin: 0 0 1.9mm 0;
  font-size: 9.2pt;
  line-height: 1.35;
  color: #223039;
  break-inside: avoid;
}}

.arg-block p {{
  margin: 0 0 1.7mm 0;
  text-align: left;
  orphans: 3;
  widows: 3;
}}

.arg-block ul {{
  margin: 0.6mm 0 1.8mm 0;
  padding-left: 4.5mm;
  list-style: none;
}}

.arg-block ul > li {{
  position: relative;
  margin-bottom: 1.05mm;
  padding-left: 1.5mm;
  font-size: 9.35pt;
  line-height: 1.36;
  orphans: 2;
  widows: 2;
}}

.arg-block ul > li::before {{
  content: "•";
  position: absolute;
  left: -2.7mm;
  color: #A8823A;
  font-weight: 600;
}}

.arg-block ol {{
  margin: 0.8mm 0 1.9mm 0;
  padding-left: 5.2mm;
  font-size: 9.25pt;
  line-height: 1.36;
}}
.arg-block ol > li {{
  margin-bottom: 1.05mm;
  orphans: 2;
  widows: 2;
}}

/* Quote box */
.quote-inline {{
  background: #FAF6EE;
  border-left: 1.9pt solid #A8823A;
  padding: 1.9mm 3.3mm;
  margin: 1.9mm 0 2.1mm 0;
  font-size: 9.05pt;
  font-style: italic;
  line-height: 1.36;
  color: #2B2520;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.quote-inline .cite {{
  display: block;
  font-style: normal;
  font-size: 7.75pt;
  color: #6E2C10;
  margin-top: 0.9mm;
}}

/* Takeaway */
.takeaway {{
  background: #FBF8F2;
  border: 0.45pt solid #D9C08A;
  border-radius: 1mm;
  padding: 1.45mm 2.8mm;
  font-size: 9pt;
  line-height: 1.33;
  color: #3A2E25;
  margin: 1.7mm 0 0 0;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.takeaway strong {{
  color: #6E2C10;
}}

/* Honest / method note */
.note-box {{
  background: #F7F6F2;
  border-left: 1.6pt solid #82776C;
  padding: 1.6mm 3mm;
  margin: 1.8mm 0;
  font-size: 8.75pt;
  line-height: 1.34;
  color: #3E3833;
  break-inside: avoid;
}}

/* Figures */
.svg-fig {{
  margin: 2.3mm 0 2.3mm 0;
  padding: 2mm 2.2mm 1.5mm 2.2mm;
  border: 0.4pt solid #DFD2B8;
  background: #FFFEFA;
  border-radius: 1.2mm;
  text-align: center;
  break-inside: avoid;
  page-break-inside: avoid;
}}
.svg-fig svg {{
  width: 100%;
  max-height: 68mm;
  height: auto;
  display: block;
  margin: 0 auto;
}}
.svg-fig figcaption {{
  font-size: 7.8pt;
  font-style: italic;
  color: #5E5650;
  margin-top: 1.3mm;
  line-height: 1.28;
}}
.svg-fig figcaption strong {{
  font-style: normal;
  color: #6E2C10;
}}

/* Tables */
table.mini-tbl {{
  width: 100%;
  border-collapse: collapse;
  margin: 1.6mm 0 2mm 0;
  font-size: 8.1pt;
  line-height: 1.28;
  hyphens: none;
  break-inside: avoid;
  page-break-inside: avoid;
}}
table.mini-tbl thead {{
  display: table-header-group;
}}
table.mini-tbl th {{
  background: #FAF6EE;
  color: #6E2C10;
  font-weight: 600;
  text-align: left;
  padding: 1.25mm 1.7mm;
  border-top: 0.7pt solid #A8823A;
  border-bottom: 0.6pt solid #A8823A;
}}
table.mini-tbl td {{
  padding: 1.1mm 1.7mm;
  border-bottom: 0.3pt solid #E3D6BC;
  vertical-align: top;
}}
table.mini-tbl tr {{
  break-inside: avoid;
  page-break-inside: avoid;
}}

a {{
  color: #3B5B6D;
  text-decoration: none;
}}

.footer-note {{
  margin-top: 5mm;
  padding-top: 2.6mm;
  border-top: 0.6pt solid #D9C08A;
  font-size: 7.9pt;
  line-height: 1.38;
  color: #5E5650;
  break-inside: avoid;
}}
.footer-note strong {{
  color: #6E2C10;
}}
"""


def build_html() -> str:
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig4 = load_svg("fig4_himalayas_dos_escalas.svg")
    fig5 = load_svg("fig5_kala_cakra_marcos.svg")
    fig6 = load_svg("fig6_australia_akarsana.svg")
    fig7 = load_svg("fig7_torre_densidades.svg")
    fig8 = load_svg("fig8_prabhupada_acintya.svg")
    fig9 = load_svg("fig9_brujula_meru_magnetismo.svg")
    fig10 = load_svg("fig10_refutacion_sailing.svg")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Flat-Earth Arguments and Vedic Cosmology</title>
  <style>{build_css()}</style>
</head>
<body>

<header class="title-banner">
  <div class="banner-medallion">
    <img src="{img_uri('cover.jpg')}" alt="Illustration of Bhū-maṇḍala">
  </div>
  <div class="banner-kicker">Organized compendium · Physics, Purāṇic cosmography, and verbatim quotes</div>
  <h1 class="banner-title">Flat-Earth Arguments<br>and Vedic Cosmology</h1>
  <p class="banner-subtitle">26 arguments collected from notes, archives, and debates, with refutations and verbatim vedabase.cc sources</p>
  <p class="banner-intro">This book compiles and organizes the flat-earth arguments examined across your Kavya archive, personal notes, <em>Śrīmad-Bhāgavatam</em> cosmology files, and the review of <em>Sailing to Jambūdvīpa</em>. Each entry states the claim, presents the technical or textual refutation, quotes verified sources verbatim, and closes with a one-sentence summary.</p>
</header>

<div class="toc-box">
  <div class="toc-heading">Structure of the compendium (5 parts · 26 entries)</div>
  <table class="toc-grid">
    <tr>
      <td>
        <span class="toc-part">Part I · Water, gravity, and density (01–05)</span>
        <span class="toc-items">01 Oceans spilling · 02 Nile River · 03 Australia and <em>ākarṣaṇa-śakti</em> · 04 Tangerine and butterflies · 05 Layered density jar.</span>
      </td>
      <td>
        <span class="toc-part">Part IV · Cosmology of the Bhāgavatam (19–23)</span>
        <span class="toc-items">19 Bhū-maṇḍala vs. <em>bhū-gola</em> · 20 Himalayas and 14 planes · 21 Ananta Śeṣa and Varāhadeva · 22 <em>Sailing to Jambūdvīpa</em> · 23 Richard Thompson (Sadāpūta dāsa).</span>
      </td>
    </tr>
    <tr>
      <td>
        <span class="toc-part">Part II · Horizon, optics, and engineering (06–12)</span>
        <span class="toc-items">06 Airliner horizon · 07 Nose-down adjustment · 08 Distant cities and refraction · 09 P900/P1000 cameras · 10 Instruments · 11 Civil engineering · 12 Balloons, Falcon 9, and splashdown.</span>
      </td>
      <td>
        <span class="toc-part">Part V · Śrīla Prabhupāda and method (24–26)</span>
        <span class="toc-items">24 Letter to Mādhava (1976) · 25 Criticism of gravity and NASA · 26 Epistemic conclusion and Vaiṣṇava method.</span>
      </td>
    </tr>
    <tr>
      <td colspan="2" style="width:100%;">
        <span class="toc-part">Part III · Maps, flights, rotation, and stars (13–18)</span>
        <span class="toc-items">13 Azimuthal projection · 14 Southern flight routes · 15 Daily spin and <em>Jyotiṣa</em> · 16 Two celestial poles, Sun, and eclipses · 17 Compass, Meru, and <em>Rupes Nigra</em> · 18 Ten falsified predictions.</span>
      </td>
    </tr>
  </table>
</div>

<!-- ==================== PART I ==================== -->
<div class="part-header">
  <span class="part-kicker">Part I</span>
  <h2 class="part-title">Water, gravity, and "density alone"</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">01</span><h3 class="arg-title">Ocean water would spill off a spinning sphere</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> water always seeks a level surface and cannot cling to the outside of a ball; on a spherical Earth, oceans would drain away into space.</div>
  <p>This argument confuses "level" with a flat Euclidean plane. A liquid at rest adopts a surface perpendicular to the force pulling on it. Because attraction points radially toward Earth's center everywhere on the globe, the equipotential resting surface is a sphere (the geoid).</p>
  <p>On a sphere there is no cosmic "down" outside the planet for water to spill toward. Water slides off a desk globe only because Earth's real gravity pulls it straight down toward the floor underneath the globe. In the theological framing of the <em>Bhagavad-gītā</em>, Kṛṣṇa upholds all planets and their elements by His own energy.</p>
  <div class="quote-inline">"I enter into each planet, and by My energy they stay in orbit. I become the moon and thereby supply the juice of life to all vegetables."<span class="cite">BG 15.13 · <a href="https://vedabase.cc/bg/15/13/">vedabase.cc/bg/15/13/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> water stays put because "level" means equal distance from the center of pull, not a flat geometric sheet.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">02</span><h3 class="arg-title">The Nile River flows "uphill" over Earth's curvature</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> the Nile travels roughly 6,650 km north; on a spherical Earth, it would have to climb up over the curve against gravity.</div>
  <p>The mistake comes from equating "north on a wall map" with "physical up." On a sphere, "up" and "down" have nothing to do with north and south: "down" always points toward Earth's center. Gravity acts perpendicular to the geoid at every location, so moving across Earth's curve at constant altitude is flat, not uphill.</p>
  <p>Measured elevations show a continuous drop from the Nile's outlet at Lake Victoria (about <strong>1,134 m</strong> above sea level at Jinja) through Murchison Falls (~620 m), Juba (~450 m), Khartoum (~380 m), and Cairo (~23 m) to the Mediterranean Sea (<strong>0 m</strong>). Earth's curvature does not "slow the Nile by 5–20%" (an error in an older saved note); channel friction and meanders slow local flow while the overall gradient stays steadily downhill.</p>
  <p class="takeaway"><strong>In one sentence:</strong> north is not up; the Nile runs steadily downhill from 1,134 m down to 0 m above sea level.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">03</span><h3 class="arg-title">If blind gravity does not exist, why don't people in Australia fall off?</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> if Earth were a globe and the <em>Bhāgavatam</em> rejects modern gravity, people in the Southern Hemisphere would hang upside down and fall into space.</div>
  <p>Centuries before Newton, Indian astronomer <strong>Bhāskarācārya</strong> (<em>Siddhānta-śiromaṇi</em>, 12th century, cited by Śrīla Prabhupāda in CC Antya 2.10) explained that on a sphere suspended in space there is no outside "down" to fall toward. Heavy objects are drawn toward Earth's center by an attractive potency named <strong><em>ākarṣaṇa-śakti</em></strong>. For someone standing in Sydney, "down" is beneath their feet and "up" is the open sky.</p>
  <p>When Śrīla Prabhupāda criticizes "the law of gravity" in SB 5.23.3, he does not deny that a dropped stone falls to the ground in Australia; he rejects attributing cosmic order to a blind impersonal law detached from Kṛṣṇa.</p>
  <div class="quote-inline">"in the Siddhānta-śiromaṇi, Chapter One (Golādhyāya), in the Bhuvana-kośa section, the nine khaṇḍas are mentioned as follows: [...] 'Within Bhārata-varṣa, there are nine khaṇḍas.'" <span class="cite">CC Antya 2.10, purport · <a href="https://vedabase.cc/cc/antya/2/10/">vedabase.cc/cc/antya/2/10/</a></span></div>
  <figure class="svg-fig">
    {fig6}
    <figcaption><strong>Figure 1.</strong> Local direction of "down" and "up" at different points on the globe under <em>ākarṣaṇa-śakti</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> nobody hangs upside down in Australia because on a sphere "down" always aims toward Earth's center.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">04</span><h3 class="arg-title">"Density and buoyancy alone": tangerines in water and butterflies</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> an unpeeled tangerine floats while a peeled one sinks, and a butterfly flies effortlessly under a force said to hold down oceans; therefore gravity does not exist, only density.</div>
  <ul>
    <li><strong>The tangerine:</strong> porous peel traps air and lowers average density below water's, so it floats; peeled, it sinks. The flaw is basic: <strong>density (g/cm³) has no direction</strong>. For water to push lighter bodies upward (Archimedes' principle), a downward pull must first give weight to the fluid.</li>
    <li><strong>Butterflies:</strong> attraction scales with each object's mass. On an ocean of trillions of tons the pull is huge; on a half-gram butterfly it equals half a gram, which its wings easily overcome by pushing air (the same flight mechanism noted for birds in SB 5.23.3 and compared by Prabhupāda to aircraft).</li>
    <li><strong>Is that <em>ākarṣaṇa-śakti</em>?</strong> No. <em>Ākarṣaṇa</em> means "attraction" (the same Sanskrit root as <em>Saṅkarṣaṇa</em> and <em>Kṛṣṇa</em>): it names the inward pull, not causeless buoyancy.</li>
  </ul>
  <div class="quote-inline">"The question of how the planets and stars are floating is also answered in this verse. It is not because of the laws of gravity. Rather, the planets and stars are enabled to float by manipulations of the air. It is due to such manipulations that big, heavy clouds float and big eagles fly in the sky. Modern airplanes like the 747 jet aircraft work in a similar way..."<span class="cite">SB 5.23.3, purport · <a href="https://vedabase.cc/sb/5/23/3/">vedabase.cc/sb/5/23/3/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> density orders what rises and sinks inside a fluid, but only because a downward force pulls first.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">05</span><h3 class="arg-title">The layered density jar experiment</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> pour honey, dish soap, water, oil, and alcohol into a glass jar and drop in a screw, grape, plastic cap, and cork: each settles in its layer without needing gravity.</div>
  <p>A density tower sorts materials by specific gravity, yet never explains orientation: <strong>why does honey go to the bottom of the jar instead of clinging to a side wall or floating at the top?</strong></p>
  <p>Because a downward pull acts on all liquids at once: 1 cm³ of honey weighs more than 1 cm³ of oil and pushes oil upward. Two repeatable tests separate density from gravity: inside a <strong>horizontal centrifuge</strong>, honey migrates outward toward the rim; in <strong>free fall</strong> (parabolic flight or orbit), the liquids keep the exact same density yet stop forming vertical layers and drift as spheres.</p>
  <figure class="svg-fig">
    {fig7}
    <figcaption><strong>Figure 2.</strong> The same density tower under vertical pull, horizontal centrifuge, and free fall.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> density sets the order in line; downward pull decides which direction the line faces.</p>
</section>

<!-- ==================== PART II ==================== -->
<div class="part-header">
  <span class="part-kicker">Part II</span>
  <h2 class="part-title">Horizon, optics, aviation, and civil engineering</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">06</span><h3 class="arg-title">The horizon looks flat from a commercial airliner window</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> passengers and pilots cruise at 10–12 km altitude and still see a flat horizon, proving there is no curve.</div>
  <p>Earth's radius (~6,371 km) is over 500 times larger than a commercial jet's cruising altitude (~11 km). At that height, geometric curvature across a normal window spans roughly <strong>1°</strong>, right on the edge of human perception. Small cabin windows, restricted viewing angles, and atmospheric haze make such a slight arc hard to judge without a calibrated straightedge.</p>
  <p>Climb higher with a rectilinear lens (no fisheye distortion) and the curve grows steadily: <strong>Concorde</strong> pilots (18 km) and <strong>U-2</strong> pilots (21 km) saw it directly; amateur weather balloons (~30 km) photograph it clearly; and from low Earth orbit (<strong>ISS</strong>, 400 km) it spans roughly 25°. That continuous climb-to-curve progression fits only a sphere.</p>
  <p class="takeaway"><strong>In one sentence:</strong> at 11 km curvature is roughly 1°, rising steadily with altitude until it stands out clearly at 20–30 km.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">07</span><h3 class="arg-title">A fast jet would have to pitch down every few seconds</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> on a curved Earth, a supersonic jet like the SR-71 would fly straight off into space unless the pilot constantly pushed the stick forward.</div>
  <p>Simple math removes the puzzle. The SR-71 Blackbird cruises at Mach 3.2 (~1 km/s). Over 2 seconds it covers 2 km; geometric drop over 2 km is <strong>0.078 × 2² = 0.31 m</strong> (31 cm). The required pitch angle is <strong>arctan(0.31 / 2,000) = 0.009°</strong>, nine thousandths of a degree. A Boeing 747 (900 km/h) covers 500 m in 2 seconds and drops just <strong>2 cm</strong>.</p>
  <p>Pilots do not steer that manually anyway: a <strong>barometric altimeter</strong> holds constant air pressure, guiding the aircraft along the curved geoid automatically, a standard instrument since the 1920s.</p>
  <div class="note-box"><strong>Methodological note (own error corrected):</strong> an earlier conversation wrongly claimed that "on a flat Earth, airplanes would have to climb continuously." That was mistaken: over a flat plane, straight-line flight keeps constant altitude. Bad arguments should be dropped even when defending the right conclusion.</div>
  <p class="takeaway"><strong>In one sentence:</strong> curvature drop over 2 s is 2 cm for an airliner, and a barometric altimeter tracks the curved geoid automatically.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">08</span><h3 class="arg-title">Cities and objects are visible across lakes where curvature should hide them</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> viral photos capture Chicago from Michigan or power towers across Lake Pontchartrain at distances said to be impossible on a globe of 6,371 km radius.</div>
  <p>The geometric distance to the horizon in kilometers is approximately <strong>d ≈ 3.57 × (√h₁ + √h₂)</strong>, with heights in meters. Standard <strong>atmospheric refraction</strong> extends sightlines by roughly 14%, and temperature inversions (warm air over cold water, typical at dawn) bend light around the curve and produce superior mirages (<em>Fata Morgana</em>).</p>
  <table class="mini-tbl">
    <thead><tr><th>Reference object</th><th>Height</th><th>Geometric range from sea level (eye at 1.7 m)</th></tr></thead>
    <tbody>
      <tr><td>Person</td><td>1.7 m</td><td>~9 km</td></tr>
      <tr><td>Tall building</td><td>100 m</td><td>~40 km</td></tr>
      <tr><td>Skyscraper</td><td>300 m</td><td>~67 km</td></tr>
      <tr><td>Willis Tower (Chicago)</td><td>442 m</td><td>~80 km (explains Michigan dawn shots, lower floors hidden)</td></tr>
      <tr><td>Burj Khalifa</td><td>828 m</td><td>~108 km</td></tr>
      <tr><td>Mount Everest</td><td>8,849 m</td><td>~340 km</td></tr>
    </tbody>
  </table>
  <ul>
    <li><strong>Selection bias:</strong> viral shots are taken at sunrise over cold water (peak refraction). Even in those Chicago and Lake Pontchartrain photos, the bases of buildings and towers vanish behind the water, a direct signature of curvature.</li>
    <li><strong>Bedford Level experiment (1870):</strong> Alfred Russel Wallace set three equidistant markers at equal height above water; the middle one stood visibly higher, confirming the bulge and winning a £500 wager against flat-earther Samuel Rowbotham.</li>
    <li><strong>Ship test:</strong> on any clear coast, departing ships sink hull first and mast last, a proof already recorded by Aristotle in the 4th century BCE.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> dawn refraction stretches visibility, yet hidden building bases and Wallace's three-marker test confirm Earth's curvature.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">09</span><h3 class="arg-title">A Nikon P900/P1000 camera shows "plasma" stars</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> zoomed to 83x–125x, stars do not look like distant suns but shifting colored disks resembling biblical descriptions.</div>
  <p>A superzoom bridge camera tries to resolve a tiny point of light through 10–40 km of turbulent air. The "plasma" blob blends four routine optical flaws: <strong>atmospheric scintillation</strong> (air layers shifting refraction), extreme-zoom <strong>chromatic aberration</strong>, sensor noise magnified by digital stabilization, and focus error (out-of-focus bokeh).</p>
  <p>A $200–500 amateur apochromatic telescope renders those same stars as crisp, steady points, Jupiter with bands and four moons, and Saturn with rings. Above the atmosphere, Hubble and JWST see zero scintillation. On Genesis, classical Christian exegesis (Augustine, <em>De Genesi ad Litteram</em>; Thomas Aquinas) read cosmological phrases as observational language (<em>loquens secundum apparentiam</em>), not astrophysics; literal flat-earth Genesis reading is a 20th-century innovation.</p>
  <p class="takeaway"><strong>In one sentence:</strong> shimmering colored orbs on a P900/P1000 are atmospheric turbulence and lens defocus, not the true structure of stars.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">10</span><h3 class="arg-title">A spirit level or altimeter in a car never detects curvature</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> driving across flat terrain with a level or altimeter never registers a downward curve.</div>
  <p>Those tools are built to follow the local geoid: a <strong>spirit level</strong> aligns perpendicular to local gravity (always radial), a <strong>barometric altimeter</strong> tracks constant pressure, and an <strong>accelerometer</strong> detects only speed changes, not curvature or steady motion.</p>
  <p>Tools built to test straightness against the ground consistently measure curvature: a <strong>horizontal laser</strong> over long distance (in the 2018 documentary <em>Behind the Curve</em>, flat-earthers themselves measured the exact spherical drop of <strong>0.078 · d² m</strong>), a <strong>theodolite</strong> across three markers (Wallace 1870), <strong>GPS</strong> (continuous 3D triangulation), and a <strong>fiber-optic gyroscope</strong>.</p>
  <p class="takeaway"><strong>In one sentence:</strong> a bubble level rides the curve; a straight laser beam or theodolite immediately shows the ground dropping away from the tangent.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">11</span><h3 class="arg-title">Civil engineering never accounts for Earth's curvature</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> bridge, tunnel, and rail engineers build strictly flat and never factor Earth's curve into real projects.</div>
  <p>On short structures the difference vanishes inside normal tolerances. On large engineering works, curvature is printed straight into the design specs and confirmed on site:</p>
  <table class="mini-tbl">
    <thead><tr><th>Structure</th><th>Length / span</th><th>Documented curvature allowance</th></tr></thead>
    <tbody>
      <tr><td>Verrazzano-Narrows Bridge (USA)</td><td>1,298 m</td><td>Tower tops stand 41 mm farther apart than tower bases.</td></tr>
      <tr><td>Akashi Kaikyō Bridge (Japan)</td><td>1,991 m</td><td>Towers diverge by 9 cm at the top.</td></tr>
      <tr><td>Humber Bridge (UK)</td><td>1,410 m</td><td>Towers diverge by 36 mm at the top.</td></tr>
      <tr><td>Lake Pontchartrain Causeway (USA)</td><td>38.4 km</td><td>Follows the curved geoid; neither shore is visible from the center.</td></tr>
      <tr><td>Channel Tunnel (France–UK)</td><td>50 km</td><td>Drilled from both ends; final alignment error was 35.8 cm.</td></tr>
      <tr><td>CERN LHC (Switzerland–France)</td><td>27 km ring</td><td>Corrects for curvature, Earth tides, and tectonics for 14 TeV beams.</td></tr>
      <tr><td>LIGO (USA)</td><td>4 km arms</td><td>Laser tubes are 3D-straight; far ends sit 1.25 m above local level.</td></tr>
      <tr><td>Trans-Australian Railway</td><td>478 km straight</td><td>Straight on a geodetic map; curved arc in 3D space.</td></tr>
    </tbody>
  </table>
  <p>Competing private firms and rival nations apply these same equations daily. Were the geometry wrong, major tunnels and bridges would miss their marks.</p>
  <p class="takeaway"><strong>In one sentence:</strong> suspension bridges, undersea tunnels, CERN, and LIGO build around Earth's curvature to millimeter accuracy.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">12</span><h3 class="arg-title">Balloon satellites, Falcon 9 "mouse," and vaporless splashdowns</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> three viral clues expose spaceflight as fake: satellites hung from balloons, a rodent on a SpaceX rocket, and capsules landing in water without giant steam clouds.</div>
  <ul>
    <li><strong>"Balloon satellites":</strong> the footage shows real high-altitude balloons (Google Project Loon at 20 km, NOAA/AEMET weather balloons at 30–35 km, NASA/NSF science payloads at 40 km, HAPS platforms, or the 2023 Chinese balloon). Their ceiling is roughly <strong>50 km</strong>; the ISS orbits at 400 km and geostationary satellites at 35,786 km. Independent test: amateur radio gear (~$200) measures the ISS <strong>Doppler shift</strong> (~28,000 km/h), a thousand times faster than any balloon.</li>
    <li><strong>Falcon 9 "mouse" (Demo-2, May 2020):</strong> chunks of condensed ice from cryogenic liquid oxygen (-183 °C) or insulating foam shedding during ascent; tumbling in supersonic flow mimics running legs. No mammal could survive 6 g, 200 dB noise, and vacuum. Shed foam famously doomed the Space Shuttle <em>Columbia</em> in 2003.</li>
    <li><strong>Splashdowns without steam clouds:</strong> 3,000 °C plasma lasts only 6–8 min at high altitude. It is followed by <strong>15–20 min of cooling under parachutes</strong> from 10 km down, leaving the ablative shield (PICA-X, Avcoat) at 100–200 °C. Had it stayed glowing red, the crew inside would have cooked; close-up Crew Dragon video does show light steam.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> each viral clip mistakes routine aerospace physics (balloons, cryogenic ice, parachute cooling) for proof of a hoax.</p>
</section>

<!-- ==================== PART III ==================== -->
<div class="part-header">
  <span class="part-kicker">Part III</span>
  <h2 class="part-title">Maps, flights, rotation, magnetism, and stars</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">13</span><h3 class="arg-title">The flat-earth map "works" for navigation</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> the disc centered on the North Pole (like the UN emblem) lays out the continents neatly and proves Earth is flat.</div>
  <p>That "flat-earth map" is the <strong>azimuthal equidistant projection</strong> of a <strong>sphere</strong>, drawn specifically to display a globe on flat paper while keeping distances accurate only from the chosen center point (the North Pole).</p>
  <p>No flat map can project a sphere without distortion. Moving away from the North Pole, the azimuthal equidistant layout violently stretches east–west distances across the Southern Hemisphere, warping Australia, South America, and Antarctica far past their real dimensions.</p>
  <p class="takeaway"><strong>In one sentence:</strong> the standard flat-earth map is literally a mathematical projection of the spherical Earth.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">14</span><h3 class="arg-title">Southern flight paths and distances prove a flat disc</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> long-haul flights take odd curved tracks because they are really flying straight lines over a flat disc.</div>
  <p>The facts run the other way. Long flights follow <strong>great-circle routes</strong> over the sphere (such as Madrid–Tokyo over Siberia) because great circles are the shortest paths in three dimensions. Southern Hemisphere routes settle the point:</p>
  <ul>
    <li><strong>Sydney–Santiago:</strong> real great-circle distance is <strong>~11,350 km</strong> (~12.5–14 hours nonstop on daily Qantas/LATAM service). On the North-Pole azimuthal flat disc, that leg stretches past <strong>22,000 km</strong> (nearly double), impossible nonstop for those airliners.</li>
    <li><strong>Buenos Aires–Sydney:</strong> real great-circle distance is <strong>~11,800 km</strong> (correcting an erroneous 8,700–9,000 km figure in an older saved note); on the flat disc it again doubles past 22,000 km. Buenos Aires–Delhi is roughly <strong>~15,800 km</strong>.</li>
    <li><strong>Public infrastructure:</strong> the direct Brazil–Angola undersea cable (SACS, active since 2018) and the quadrennial Vendée Globe solo yacht race around Antarctica (with public GPS tracks) match the globe precisely and fail on a vast ice-walled disc.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> direct southern flights like Sydney–Santiago and the SACS undersea cable are incompatible with the flat azimuthal disc.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">15</span><h3 class="arg-title">If Earth spun at 1,000 mph we would feel it (and the <em>Bhāgavatam</em> keeps it fixed)</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> nobody feels moving at 1,600 km/h on the equator, and the Fifth Canto leaves Bhū-maṇḍala fixed while the Sun and stars revolve.</div>
  <p>In physics, humans feel <strong>acceleration</strong>, never constant velocity (just as passengers sit calmly inside a jet cruising at 900 km/h). The question also touches both classical astronomy and scriptural framing:</p>
  <ul>
    <li><strong>Two 24-hour turns do not stack:</strong> by geometry, the Sun and Earth cannot both complete an independent daily turn (they would yield 12-hour days or lock one side in permanent daylight).</li>
    <li><strong>Two frames inside <em>Jyotiṣa</em>:</strong> the majority tradition (<em>Sūrya-siddhānta</em>, Bhāskarācārya) keeps the spherical Earth still and moves the sky via cosmic wind (<em>pravaha-vāyu</em>); <strong>Āryabhaṭa</strong> (5th century CE, <em>Āryabhaṭīya</em>) explained the daily cycle by Earth's rotation, like a boat rider watching fixed shore trees sweep backward.</li>
    <li><strong>Slow motions coexist; ground tests decide:</strong> axial precession (<em>ayana-calana</em>, ~25,772 years) fits both frames. Modern physics assigns the daily <strong>15°/hour</strong> turn to Earth based on ground tests that never look at stars: <strong>Foucault's pendulum</strong>, <strong>ring-laser gyroscopes</strong>, and the <strong>Coriolis effect</strong> (opposite hurricane spin in each hemisphere).</li>
  </ul>
  <div class="quote-inline">"Thus the chariot of the sun-god, which is trayīmaya, or worshiped by the words oṁ bhūr bhuvaḥ svaḥ, travels through the four residences mentioned above at a speed of 3,400,800 yojanas [27,206,400 miles] in a muhūrta."<span class="cite">SB 5.21.12 · <a href="https://vedabase.cc/sb/5/21/12/">vedabase.cc/sb/5/21/12/</a></span></div>
  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Figure 3.</strong> Two reference frames (geocentric and inertial) for the same daily relative turn and ~23.5° tilt.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> steady speed is imperceptible; fixed ground with a turning sky and a spinning Earth are two frames for the same turn, and Foucault/Coriolis measure the 15°/h on the ground.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">16</span><h3 class="arg-title">One celestial pole (Dhruvaloka), changing Sun size, and sunless poles</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> all stars turn around a single fixed polestar, and Earth's frozen poles never receive sunlight.</div>
  <ul>
    <li><strong>Two opposite celestial poles:</strong> in the Northern Hemisphere stars circle counterclockwise around <strong>Polaris</strong>; in the South (Australia, Chile, South Africa) they circle clockwise around <strong>Sigma Octantis</strong>, and the Southern Cross is invisible from Europe. A single flat disc allows only one center of spin.</li>
    <li><strong>Constant solar size and eclipses:</strong> a nearby Sun circling above a flat disc would swing wildly in apparent size through the day. Through a solar filter, it holds steady at <strong>0.53°</strong> from dawn to dusk. Earth's shadow during lunar eclipses is always <strong>circular</strong> from every angle, possible only for a sphere.</li>
    <li><strong>The poles do get sunlight:</strong> both North and South Poles receive <strong>six straight months of sun</strong> and six of night from the ~23.5° relative tilt (the annual <em>uttarāyaṇa</em> / <em>dakṣiṇāyana</em> cycle of SB 5.21.4). They stay icy because the rays arrive low and slanted.</li>
    <li><strong>About Dhruvaloka:</strong> Sanskrit <em>dhruva</em> means "fixed, unmoving." In the <em>Bhāgavatam</em> Dhruvaloka stays fixed for the whole <em>kalpa</em>; observationally, visible Polaris shifts slowly over millennia due to axial precession.</li>
  </ul>
  <div class="quote-inline">"Established by the supreme will of the Supreme Personality of Godhead, the polestar, which is the planet of Mahārāja Dhruva, constantly shines as the central pivot for all the stars and planets. The unsleeping, invisible, most powerful time factor causes these luminaries to revolve around the polestar without cessation."<span class="cite">SB 5.23.2 · <a href="https://vedabase.cc/sb/5/23/2/">vedabase.cc/sb/5/23/2/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> two counter-rotating celestial poles, a steady 0.53° Sun, circular eclipse shadows, and six-month polar sunlight rule out a single flat disc.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">17</span><h3 class="arg-title">The compass points to Mount Meru or the magnetic rock <em>Rupes Nigra</em></h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> compasses align to a giant magnetic mountain at the center of the flat disc (Sumeru or <em>Rupes Nigra</em>).</div>
  <ul>
    <li><strong>Absent from the <em>Vedas</em>:</strong> neither the <em>Vedas</em>, the <em>Śrīmad-Bhāgavatam</em>, nor the <em>Sūrya-siddhānta</em> state that compasses point to Meru. The <em>Bhāgavatam</em> describes Sumeru as pure <strong>gold</strong> (SB 5.16.7), which is non-magnetic. Magnets (<em>ākarṣa</em>) appear as an analogy showing that matter moves under a higher power (SB 4.11.17).</li>
    <li><strong>The magnetic pole moves:</strong> needles follow not the fixed geographic/celestial North Pole (pointing under Dhruva), but the <strong>magnetic north pole</strong> of <em>bhū-gola</em>, which has shifted more than 2,000 km from Canada toward Siberia over the past century (~40–50 km/year). Compasses stay practical in mid-latitudes (small declination) and turn unreliable near the poles.</li>
    <li><strong><em>Rupes Nigra</em> is not Vedic:</strong> that magnetic "Black Rock" comes solely from medieval and Renaissance European cartography (the 14th-century <em>Inventio Fortunata</em> and Mercator's Arctic maps of 1569 and 1595).</li>
  </ul>
  <div class="quote-inline">"My dear Dhruva, the Supreme Personality of Godhead is uncontaminated by the material modes of nature. He is the remote cause of the creation of this material cosmic manifestation. When He gives the impetus, many other causes and effects are produced, and thus the whole universe moves, just as iron moves by the integrated force of a magnet."<span class="cite">SB 4.11.17 · <a href="https://vedabase.cc/sb/4/11/17/">vedabase.cc/sb/4/11/17/</a></span></div>
  <div class="quote-inline">Tamāla Kṛṣṇa: "So something's wrong with their instrument. When they fly from Los Angeles and their compass..."<br>Śrīla Prabhupāda: "Nothing is wrong. From their estimate it is all right. But there is superior power."<span class="cite">Conversation in Vṛndāvana, July 3, 1977 · <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a></span></div>
  <figure class="svg-fig">
    {fig9}
    <figcaption><strong>Figure 4.</strong> Fixed celestial axis (Meru / Dhruva), moving magnetic north pole of <em>bhū-gola</em>, and European origin of <em>Rupes Nigra</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> a compass tracks the moving magnetic field of <em>bhū-gola</em> (not Meru), and <em>Rupes Nigra</em> is 16th-century European lore absent from the <em>Vedas</em>.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">18</span><h3 class="arg-title">Ten flat-earth predictions tested against observation</h3></div>
  <div class="arg-claim"><span class="field-label">Scientific test (Lakatos &amp; Occam's razor):</span> a sound model makes testable predictions. Flat-earthism demands a separate ad-hoc patch for each fact; a sphere explains all ten with one geometry.</div>
  <table class="mini-tbl">
    <thead><tr><th>#</th><th>Flat-disc prediction</th><th>Observable reality</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Shortest flight paths are straight lines on the map.</td><td>They are great circles (Madrid–Tokyo over Siberia).</td></tr>
      <tr><td>2</td><td>One single center of star rotation.</td><td>Two opposite poles: Polaris (north) and Sigma Octantis (south).</td></tr>
      <tr><td>3</td><td>The Sun changes angular size sharply across the day.</td><td>Constant at 0.53° from sunrise to sunset.</td></tr>
      <tr><td>4</td><td>Elliptical or straight-line shadow in lunar eclipses.</td><td>Always circular from every orientation.</td></tr>
      <tr><td>5</td><td>Plumb bobs lean toward the disc's center of mass.</td><td>Always perpendicular to the local surface.</td></tr>
      <tr><td>6</td><td>Horizon stretches indefinitely in clear air.</td><td>Capped near 3.57 × √h km by curvature.</td></tr>
      <tr><td>7</td><td>Noon shadows converge toward a nearby Sun.</td><td>Parallel (Eratosthenes' measurement, 240 BCE).</td></tr>
      <tr><td>8</td><td>Same constellations visible from every latitude.</td><td>Southern Cross is invisible from the north.</td></tr>
      <tr><td>9</td><td>Direct Brazil–Angola cable would be impossibly long.</td><td>SACS undersea cable operational since 2018.</td></tr>
      <tr><td>10</td><td>Rapid Antarctic circumnavigation is impossible.</td><td>Vendée Globe race sailed every 4 years with public GPS.</td></tr>
    </tbody>
  </table>
  <p class="takeaway"><strong>In one sentence:</strong> ten out of ten flat-disc predictions fail everyday tests that require zero reliance on any space agency.</p>
</section>

<!-- ==================== PART IV ==================== -->
<div class="part-header">
  <span class="part-kicker">Part IV</span>
  <h2 class="part-title">Cosmology of <em>Śrīmad-Bhāgavatam</em> and literalist readings</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">19</span><h3 class="arg-title">The Fifth Canto depicts flat <em>Bhū-maṇḍala</em>, so our Earth must be flat</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> the <em>Bhāgavatam</em> describes a circular disc of seven islands and concentric oceans; accepting a spherical Earth contradicts scripture.</div>
  <p>This confuses three separate scales named with distinct Sanskrit words: <strong><em>brahmāṇḍa</em></strong> (the hollow spherical universe, 500 million <em>yojanas</em> across), <strong><em>Bhū-maṇḍala</em></strong> (<em>maṇḍala</em> = flat horizontal disc crossing the middle of that sphere, with Jambūdvīpa at its center and Lokāloka 125 million <em>yojanas</em> from Sumeru), and <strong><em>bhū-gola</em></strong> (<em>gola</em> = sphere/globe, naming our physical planet in the <em>Sūrya-siddhānta</em> and <em>Siddhānta-śiromaṇi</em>).</p>
  <p>Even inside the Fifth Canto, SB 5.21.8–9 states that sunrise occurs diametrically opposite sunset and midday diametrically opposite midnight, exactly the geometry of a sphere lit by a distant Sun.</p>
  <div class="quote-inline">"The planetary system known as Bhū-maṇḍala resembles a lotus flower, and its seven islands resemble the whorl of that flower. The length and breadth of the island known as Jambūdvīpa, which is situated in the middle of the whorl, are one million yojanas [eight million miles]. Jambūdvīpa is round like the leaf of a lotus flower."<span class="cite">SB 5.16.5 · <a href="https://vedabase.cc/sb/5/16/5/">vedabase.cc/sb/5/16/5/</a></span></div>
  <div class="quote-inline">"With great deliberation, they have established the truth that the distance between Sumeru and the mountain known as Lokāloka is one fourth of the diameter of the universe—or, in other words, 125,000,000 yojanas [1 billion miles]."<span class="cite">SB 5.20.38 · <a href="https://vedabase.cc/sb/5/20/38/">vedabase.cc/sb/5/20/38/</a></span></div>
  <div class="quote-inline">"People living in countries at points diametrically opposite to where the sun is first seen rising will see the sun setting, and if a straight line were drawn from a point where the sun is at midday, the people in countries at the opposite end of the line would be experiencing midnight."<span class="cite">SB 5.21.9 · <a href="https://vedabase.cc/sb/5/21/8-9/">vedabase.cc/sb/5/21/8-9/</a></span></div>
  <figure class="svg-fig">
    {fig2}
    <figcaption><strong>Figure 5.</strong> Three cosmic scales: universal sphere (<em>brahmāṇḍa</em>), horizontal disc (<em>Bhū-maṇḍala</em>), and spherical planet (<em>bhū-gola</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> <em>Bhū-maṇḍala</em> is the horizontal disc of the planetary system, not the small spherical planet (<em>bhū-gola</em>) beneath our feet.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">20</span><h3 class="arg-title">10,000-<em>yojana</em> Himalayas and 14 planes refute modern geography</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> modern maps show an 8.85 km Everest, not 129,000 km mountain walls or fourteen planes; therefore secular geography hides whole continents.</div>
  <p>The <em>Bhāgavatam</em> connects a cosmic scale (<em>Niṣadha, Hemakūṭa, and Himālaya</em> standing 10,000 <em>yojanas</em> tall, SB 5.16.9) directly to physical India: the <em>Alakanandā</em> branch of the Ganges flows through Bhārata-varṣa to the salt ocean (linked by Prabhupāda to Gaṅgā-sāgara and Prayāga, SB 5.17.9), and the text names real rivers and mountains such as Govardhana, Vindhya, Yamunā, Godāvarī, Narmadā, Kāverī, and Sindhu (SB 5.19.16–18).</p>
  <p>The fourteen planes (<em>lokas</em>) are graded by consciousness, karma, and bodily form. In <em>Kali-yuga</em> we perceive only the visible physical stretch of Bhārata-varṣa; higher realms of <em>Bhū-maṇḍala</em> operate beyond ordinary sensory access.</p>
  <div class="quote-inline">"At the present moment Bhārata-bhūmi, or Bhārata-varṣa, is a small piece of land extending from the Himalaya Mountains to Cape Comorin."<span class="cite">SB 5.4.9, purport · <a href="https://vedabase.cc/sb/5/4/9/">vedabase.cc/sb/5/4/9/</a></span></div>
  <div class="quote-inline">"The measurements given herein, such as 10,000 yojanas or 100,000 yojanas, should be considered correct because they have been given by Śukadeva Gosvāmī. Our experimental knowledge can neither verify nor disprove the statements of Śrīmad-Bhāgavatam. We should simply hear these statements from the authorities."<span class="cite">SB 5.16.10, purport · <a href="https://vedabase.cc/sb/5/16/10/">vedabase.cc/sb/5/16/10/</a></span></div>
  <figure class="svg-fig">
    {fig4}
    <figcaption><strong>Figure 6.</strong> Link between the cosmic <em>Himālaya</em> and India's physical Himalayas via the Ganges (<em>Alakanandā</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> the <em>Bhāgavatam</em> links cosmic scale to physical India; limited perception in <em>Kali-yuga</em> does not imply hidden continents on ordinary maps.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">21</span><h3 class="arg-title">Earth floats on flat water and Ananta Śeṣa holds a flat disc</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> Varāhadeva lifting Earth out of water and Ananta Śeṣa upholding <em>Bhū-maṇḍala</em> show that our planet sits flat upon cosmic water.</div>
  <p>This mixes two separate waters and two scales: the saltwater ocean <em>Lavaṇodadhi</em> surrounds Jambūdvīpa on the middle plane (SB 5.20.2), while the <strong>Garbhodaka Ocean</strong> lies <strong>100,000 <em>yojanas</em> down</strong> (70,000 to Pātāla plus 30,000 to Ananta Śeṣa, SB 5.24.7 and 5.25.1). Ananta Śeṣa is not a stone pillar but the <em>Saṅkarṣaṇa</em> potency holding the entire <em>kṣiti-maṇḍalam</em> like a white mustard seed.</p>
  <p>Likewise, Śrī Varāha lifting the Earth (<em>mahīm</em>) during universal devastation describes a transcendental rescue of the submerged planetary system (SB 3.13.31, purport), not hydrostatic proof that today's planet sits flat on ordinary liquid water.</p>
  <div class="quote-inline">"Lord Boar very easily took the earth on His tusks and got it out of the water. Thus He appeared very splendid."<span class="cite">SB 3.13.31 · <a href="https://vedabase.cc/sb/3/13/31/">vedabase.cc/sb/3/13/31/</a></span></div>
  <div class="quote-inline">"Śukadeva Gosvāmī continued: This great universe, situated on one of Lord Anantadeva's thousands of hoods, appears just like a white mustard seed. It is infinitesimal compared to the hood of Lord Ananta."<span class="cite">SB 5.25.2 · <a href="https://vedabase.cc/sb/5/25/2/">vedabase.cc/sb/5/25/2/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> <em>Lavaṇodadhi</em> and the Garbhodaka Ocean lie 100,000 <em>yojanas</em> apart, and Ananta Śeṣa's support is energetic, not a floor under a plate.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">22</span><h3 class="arg-title">The Pāṇḍavas ruled Jambūdvīpa: <em>Sailing to Jambūdvīpa</em></h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> in <em>Sailing to Jambūdvīpa</em> (Part 1, 2015, <em>iskcon-truth.com</em>), Māyeśvara dāsa argues that the <em>Bhāgavatam</em> endorses modern flat-earth theory and that other divisions of Bhārata-varṣa and Jambūdvīpa can be reached by boat.</div>
  <p>Two points can be granted fairly: in the Fifth Canto <em>Bhū-maṇḍala</em> is a flat circular disc, and drawing a blue sphere bobbing in a saltwater ocean (as in one graphic animation) is a debatable artistic choice. The rest of the thesis fails on <strong>seven concrete points</strong>:</p>
  <ol>
    <li><strong>Self-refutation via <em>Golādhyāya</em>:</strong> the essay cites CC Antya 2.10, which directs readers to <em>Siddhānta-śiromaṇi</em> ch. 1 (<em>Golādhyāya</em>). That title means "Chapter on the Sphere": the very work confirming the nine <em>khaṇḍas</em> proves Earth is spherical and upheld by <em>ākarṣaṇa-śakti</em>.</li>
    <li><strong>Selective omission of Prabhupāda:</strong> it leaves out SB 1.12.5 defining <em>jambū-dvīpa</em> as "the globe or planet of our residence," SB 1.16.12 calling <em>varṣas</em> modern continents, and <em>770705dcvrn</em> rejecting both "flat" and "round" under <em>acintya</em>.</li>
    <li><strong>Clash with 2015 flat-earthism:</strong> online models place the Arctic at center with a ~50 km Sun hovering ~5,000 km up. The <em>Bhāgavatam</em> centers Sumeru in Ilāvṛta-varṣa, places Bhārata-varṣa on the southern rim, and traces a solar orbit of 95,100,000 <em>yojanas</em> (SB 5.21.7).</li>
    <li><strong>Pre-NASA observations:</strong> two opposite celestial poles, true 0° sunsets, Antarctic midnight sun, and Sydney–Santiago flights refute a single flat disc without invoking any space agency.</li>
    <li><strong>The boat claim refutes itself:</strong> the <em>Mārkaṇḍeya Purāṇa</em> line quoted by the author calls the nine divisions "mutually inaccessible," and no physical 129,000 km walls block flights past the 8.85 km Everest.</li>
    <li><strong>Misuse of the Pāṇḍavas (<em>Vana Parva</em>):</strong> the Pāṇḍavas and Parīkṣit held Jambūdvīpa through symbolic tribute (<em>balim</em>, lecture 740109sbla) in an era when demigods still appeared visibly; journeys led by sages do not prove ordinary boats can sail there today.</li>
    <li><strong>Forced reading of the 1977 Varāha talk:</strong> that conversation only clarified what Varāha lifted in SB 3.13.41, never endorsing internet flat-earth theory.</li>
  </ol>
  <div class="quote-inline">"Mahārāja Parīkṣit then conquered all parts of the earthly planet—Bhadrāśva, Ketumāla, Bharata, the Northern portion of Kurujāṅgala, Kimpuruṣa, etc.—and exacted tributes from their respective rulers."<span class="cite">SB 1.16.12 · <a href="https://vedabase.cc/sb/1/16/12/">vedabase.cc/sb/1/16/12/</a></span></div>
  <div class="quote-inline">"Among the nine varṣas, the tract of land known as Bhārata-varṣa is understood to be the field of fruitive activities. Learned scholars and saintly persons declare the other eight varṣas to be meant for very highly elevated pious persons. After returning from the heavenly planets, they enjoy the remaining results of their pious activities in these eight earthly varṣas."<span class="cite">SB 5.17.11 · <a href="https://vedabase.cc/sb/5/17/11/">vedabase.cc/sb/5/17/11/</a></span></div>
  <div class="quote-inline">"No forceful entrance is allowed there. The tiny material scientists and engineers who have discovered vehicles to travel over a few thousand miles in outer space will not be allowed entrance. That is not the way to reach the better planets. One must qualify himself to enter into such happy planets by sacrifice and service."<span class="cite">SB 1.12.5, purport · <a href="https://vedabase.cc/sb/1/12/5/">vedabase.cc/sb/1/12/5/</a></span></div>
  <figure class="svg-fig">
    {fig10}
    <figcaption><strong>Figure 7.</strong> Comparison of <em>Sailing to Jambūdvīpa</em> (2015 flat-earthism), classical Indian astronomy, and the Fifth Canto.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> shrinking <em>Bhū-maṇḍala</em> into a disc reachable by boat contradicts everyday observation, the <em>Golādhyāya</em>, and the <em>Bhāgavatam</em> itself.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">23</span><h3 class="arg-title">Richard L. Thompson (Sadāpūta dāsa) and Vedic astronomy support flat earth</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> Vaiṣṇava scholars who defend Fifth Canto cosmology basically back a literal flat-earth model.</div>
  <p>The record shows the opposite. Richard L. Thompson (Sadāpūta dāsa), Cornell Ph.D. in mathematics and founding member of the Bhaktivedanta Institute, wrote three books (<em>Vedic Cosmography and Astronomy</em>, 1989; <em>Mysteries of the Sacred Universe</em>, 2000; <em>Maya: The World as Virtual Reality</em>, 2003) proving the Fifth Canto is <strong>not a naive flat-earth model</strong>.</p>
  <p>He demonstrates that <em>Bhū-maṇḍala</em> encodes four overlapping models at once: (1) a stereographic polar projection of the Earth globe (like a medieval astrolabe), (2) a map of the <strong>ecliptic plane</strong> whose concentric rings match planetary orbits, (3) a topographical map of south-central Asia, and (4) a map of higher-dimensional realms of the demigods. He also points out that the canonical <em>Sūrya-siddhānta</em> treats Earth as a fixed globe in space to calculate eclipses accurately.</p>
  <p class="takeaway"><strong>In one sentence:</strong> Sadāpūta dāsa showed mathematically that <em>Bhāgavatam</em> cosmology joins a spherical Earth, the ecliptic plane, and higher dimensions, not literal flat-earthism.</p>
</section>

<!-- ==================== PART V ==================== -->
<div class="part-header">
  <span class="part-kicker">Part V</span>
  <h2 class="part-title">What Śrīla Prabhupāda actually taught and Vaiṣṇava method</h2>
</div>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">24</span><h3 class="arg-title">Śrīla Prabhupāda taught that Earth is flat like a plate</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> arguing that Earth is round contradicts the founder-ācārya of ISKCON.</div>
  <p>That claim leaves out his plainest written statement on the subject. On <strong>October 3, 1976</strong>, from Vṛndāvana, Śrīla Prabhupāda answered a letter from Mādhava about universal structure and drew a clear line between local appearance and global shape. Had he believed Earth is literally flat, the phrase <em>"appears flat, but it is round"</em> would make no sense.</p>
  <div class="quote-inline">"Some portion of the earth is flat. When you stand in any place you see flat, so for us to some extent it appears flat, but it is round. Simply keep faith that whatever we describe, that is a fact. After all, we are an insignificant creature in the universe, so whether you take the modern scientists or Sukadeva Goswami, it is inconceivable. It is best to keep faith in Sukadeva Goswami, because actually our only business is to go back to home, back to Godhead. So whether Sukadeva Goswami or the modern scientists are right or wrong, it is nothing interesting to us. We want to go back to home, back to Godhead—yanti mad-yajino'pi mam. [...] P.S. Bharata-varsa in 5th Canto refers to the whole earth"<span class="cite">Letter to Mādhava, October 3, 1976 (Vṛndāvana) · <a href="https://vedabase.cc/letters/letter-to-madhava-4/">vedabase.cc/letters/letter-to-madhava-4/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> in his own 1976 letter, Śrīla Prabhupāda wrote plainly: "to some extent it appears flat, but it is round."</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">25</span><h3 class="arg-title">Śrīla Prabhupāda criticized gravity and NASA, so he backs flat earth</h3></div>
  <div class="arg-claim"><span class="field-label">Claim:</span> because Prabhupāda challenged modern scientists and cited the Fifth Canto against blind gravity, questioning flat-earth claims betrays his mood.</div>
  <p>Documented texts from 1975–1977 reveal a clear focus: Prabhupāda did not endorse a flat-earth camp; he attacked materialistic arrogance that tries to explain the cosmos without Kṛṣṇa and emphasized that the full creation is <strong><em>acintya</em></strong> (inconceivable) to limited senses. In SB 5.16.1 he freely adopted modern science's 93,000,000-mile figure as the radius of Bhū-maṇḍala.</p>
  <div class="quote-inline">"In this verse it is stated that the planetary system known as Bhū-maṇḍala extends to the limits of the sunshine. According to modern science, the sunshine reaches earth from a distance of 93,000,000 miles. If we calculate according to this modern information, 93,000,000 miles can be considered the radius of Bhū-maṇḍala."<span class="cite">SB 5.16.1, purport · <a href="https://vedabase.cc/sb/5/16/1/">vedabase.cc/sb/5/16/1/</a></span></div>
  <div class="quote-inline">Prabhupāda: "No, no. Formerly they were under the impression the world is flat. And now they are saying round. So what they'll say after few years?" [...] Bhakti-prema: "Everything we conceived, that is wrong?" / Prabhupāda: "Everything you conceived, that is wrong."<span class="cite">Conversation in Vṛndāvana, July 5, 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> rejecting materialistic pride and marking the limits of empiricism does not endorse internet flat-earthism.</p>
</section>

<section class="arg-block">
  <div class="arg-header"><span class="arg-num">26</span><h3 class="arg-title">Epistemic conclusion and Vaiṣṇava method</h3></div>
  <div class="arg-claim"><span class="field-label">Common pattern:</span> every flat-earth objection gathered in this compendium follows the exact same five-step template.</div>
  <ol>
    <li>Point to a <strong>real physical phenomenon</strong> (dawn refraction, camera chromatic aberration, rocket ice, a floating tangerine, flat appearance at low altitude).</li>
    <li><strong>Overstretch</strong> the observation outside its scale or context.</li>
    <li>Jump straight to <strong>"Earth is flat."</strong></li>
    <li><strong>Ignore the controlled parallel test</strong> (Wallace's theodolite, apochromatic telescope, Sydney–Santiago flights, bridge/tunnel engineering, Doppler shift).</li>
    <li>When evidence contradicts the disc, invoke a <strong>larger unfalsifiable conspiracy</strong>.</li>
  </ol>
  <p>In Vedic terms, an unfalsifiable patchwork is not <em>jñāna</em> (knowledge) but <em>kalpanā</em> (imaginative speculation). <em>Śrīmad-Bhāgavatam</em> cosmology stands untouched at its own level (<em>aprākṛta-darśana</em> and a theocentric universe upheld by Kṛṣṇa) without borrowing weak physical claims. Following the classical <em>ācāryas</em>, keeping both categories distinct preserves honesty and intellectual strength.</p>
  <figure class="svg-fig">
    {fig8}
    <figcaption><strong>Figure 8.</strong> Contrast between the false modern binary (flat earth vs. materialism) and Śrīla Prabhupāda's approach.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> an unfalsifiable claim is <em>kalpanā</em>, not <em>jñāna</em>; honoring the <em>Bhāgavatam</em> calls for rigor both with scripture and with physical evidence.</p>
</section>

<footer class="footer-note">
  <strong>Verified sources:</strong> all English scriptural quotations are verbatim from pre-revision editions at <a href="https://vedabase.cc/">vedabase.cc</a> (<em>BG 15.13; CC Antya 2.10; SB 1.12.5, 1.16.12, 3.13.31, 4.11.17, 5.4.9, 5.16.1, 5.16.5, 5.16.10, 5.17.11, 5.20.38, 5.21.8–9, 5.21.12, 5.23.2, 5.23.3, 5.25.2</em>), the October 3, 1976 letter to Mādhava comes from <a href="https://vedabase.cc/letters/letter-to-madhava-4/">vedabase.cc/letters/letter-to-madhava-4/</a>, and the 1977 transcripts come from <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a> and <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a>. Compiled from your Kavya archive (<em>tierra-plana-objeciones-tecnicas</em>, <em>terraplanismo</em>, <em>Vedic Cosmology - Earth Round Not Flat</em>), <em>notes/</em> (<em>Richard Thompson / Sadāpūta dāsa</em>), and <em>cosmologia-bhagavatam</em>. Set in EB Garamond.
</footer>

</body>
</html>
"""


def main():
    html = build_html()
    HTML_OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {HTML_OUT} ({len(html):,} chars)")

    cleaned = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    no_quotes = re.sub(r'<div class="quote-inline">.*?</div>', "", cleaned, flags=re.S)
    em_hits = [ln for ln in no_quotes.splitlines() if "—" in ln]
    print(f"EM_DASHES_OUTSIDE_QUOTES: {len(em_hits)}")
    if em_hits:
        for ln in em_hits[:5]:
            print("  EM_HIT:", ln.strip()[:120])

    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    vedabase_io_hits = len(re.findall(r"vedabase\.io", cleaned, re.I))
    print(f"VEDABASE_IO_HITS: {vedabase_io_hits}")

    banned = [
        "delve", "tapestry", "a testament to", "navigate the landscape",
        "the realm of", "embark on a journey", "unlock", "unleash", "harness",
        "elevate", "leverage", "robust", "seamless", "cutting-edge",
        "game-changer", "synergy", "foster", "cultivate", "resonate",
        "underscore", "myriad", "plethora", "it's not just", "in today's fast-paced",
        "at the end of the day", "the bottom line", "it's worth noting",
        "important to note", "dive in",
    ]
    low = no_quotes.lower()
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
