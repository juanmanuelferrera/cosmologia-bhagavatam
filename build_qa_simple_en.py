#!/usr/bin/env python3
"""Build simple progressive Q&A booklet in English: 'Cosmology of Śrīmad-Bhāgavatam: Questions & Answers'."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
DIAG = ROOT / "diagrams_en"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
HTML_OUT = ROOT / "qa_simple_en.html"
PDF_OUT = ROOT / "Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf"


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
  margin: 16.5mm 16mm 17mm 16mm;
  background: #FFFFFF;
  @top-right {{
    content: "Cosmology of Śrīmad-Bhāgavatam · Questions & Answers";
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
  margin: 14mm 16mm 16mm 16mm;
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
  font-size: 9.9pt;
  line-height: 1.42;
  hyphens: auto;
  -webkit-font-smoothing: antialiased;
}}

/* Minimalist header banner on Page 1 */
.title-banner {{
  background: #FAF6EE;
  border-top: 1.2pt solid #A8823A;
  border-bottom: 0.8pt solid #A8823A;
  padding: 6mm 6mm 5.2mm 6mm;
  margin: 0 0 6mm 0;
  overflow: hidden;
}}

.banner-medallion {{
  float: right;
  width: 24mm;
  height: 24mm;
  border-radius: 50%;
  border: 1pt solid #A8823A;
  padding: 1mm;
  background: #FFFFFF;
  margin: 0 0 0 5mm;
}}

.banner-medallion img {{
  display: block;
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
}}

.banner-kicker {{
  font-size: 7.2pt;
  font-weight: 500;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: #A8823A;
  margin: 0 0 1.4mm 0;
}}

.banner-title {{
  font-size: 20pt;
  font-weight: 500;
  line-height: 1.12;
  color: #6E2C10;
  margin: 0 0 1.4mm 0;
}}

.banner-subtitle {{
  font-size: 10.6pt;
  font-style: italic;
  color: #3A322C;
  margin: 0 0 2.4mm 0;
}}

.banner-intro {{
  font-size: 8.7pt;
  line-height: 1.38;
  color: #5E5650;
  margin: 0;
  clear: none;
}}

/* Question block */
.qa-block {{
  margin: 0 0 5.4mm 0;
  padding-bottom: 4mm;
  border-bottom: 0.35pt solid #E3D6BC;
}}

.qa-block:last-of-type {{
  border-bottom: none;
}}

.q-header {{
  display: block;
  margin: 0 0 2mm 0;
  break-after: avoid;
}}

.q-num {{
  display: inline-block;
  font-size: 7.8pt;
  font-weight: 600;
  letter-spacing: 0.1em;
  color: #FFFFFF;
  background: #A8823A;
  padding: 0.5mm 2mm;
  border-radius: 1mm;
  margin-right: 2.2mm;
  vertical-align: 1pt;
}}

h2.q-title {{
  display: inline;
  font-size: 12.1pt;
  font-weight: 600;
  line-height: 1.24;
  color: #6E2C10;
  margin: 0;
  hyphens: none;
}}

.qa-block p {{
  margin: 0 0 2mm 0;
  text-align: left;
  orphans: 3;
  widows: 3;
}}

.qa-block ul {{
  margin: 0.8mm 0 2.2mm 0;
  padding-left: 4.5mm;
  list-style: none;
}}

.qa-block ul > li {{
  position: relative;
  margin-bottom: 1.1mm;
  font-size: 9.5pt;
  line-height: 1.38;
  text-align: left;
}}

.qa-block ul > li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8.5pt;
  position: absolute;
  left: -3.4mm;
  top: 0;
}}

.qa-block ol {{
  margin: 0.8mm 0 2.2mm 0;
  padding-left: 5mm;
}}

.qa-block ol > li {{
  margin-bottom: 1.1mm;
  font-size: 9.3pt;
  line-height: 1.36;
  text-align: left;
}}

.qa-block ol > li::marker {{
  color: #6E2C10;
  font-weight: 600;
}}

.quote-inline {{
  margin: 1.8mm 0 2.2mm 0;
  padding: 1.8mm 3.2mm;
  border-left: 1.6pt solid #D9C08A;
  background: #FFFDFA;
  font-size: 9pt;
  line-height: 1.36;
  font-style: italic;
  color: #2C2621;
  break-inside: avoid;
}}

.quote-inline span.cite {{
  display: block;
  font-size: 7.6pt;
  font-style: normal;
  color: #6E2C10;
  text-align: right;
  margin-top: 0.7mm;
}}

.proj-box {{
  margin: 2mm 0 2.4mm 0;
  padding: 2.2mm 3.4mm;
  background: #FAF6EE;
  border: 0.5pt dashed #A8823A;
  border-left: 2pt solid #A8823A;
  font-size: 9.1pt;
  line-height: 1.38;
  color: #2C2621;
  break-inside: avoid;
}}

.proj-label {{
  font-size: 7pt;
  font-weight: 600;
  letter-spacing: 0.13em;
  text-transform: uppercase;
  color: #7A5C3E;
  margin: 0 0 1mm 0;
}}

.sub-label {{
  font-size: 7.4pt;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6E2C10;
  margin: 2.6mm 0 1mm 0;
  padding-bottom: 0.6mm;
  border-bottom: 0.3pt solid #D9C08A;
  break-after: avoid;
}}

.honesty-note {{
  margin: 2mm 0 2.4mm 0;
  padding: 1.8mm 3mm;
  background: #F4EFE4;
  border-left: 1.6pt solid #5E5650;
  font-size: 8.4pt;
  line-height: 1.35;
  color: #3A322C;
  break-inside: avoid;
}}

p.takeaway {{
  margin: 2mm 0 0 0;
  padding: 1.7mm 3mm;
  background: #F6EFE2;
  border-left: 2pt solid #6E2C10;
  font-size: 9.1pt;
  line-height: 1.35;
  color: #1E1A17;
  break-inside: avoid;
}}

p.takeaway strong {{
  color: #6E2C10;
  font-weight: 600;
}}

/* Diagrams */
figure.svg-fig {{
  margin: 2.2mm 0 2.6mm 0;
  padding: 1.5mm 1.8mm 1.3mm 1.8mm;
  border: 0.45pt solid #D9C08A;
  background: #FFFDFA;
  break-inside: avoid;
}}

figure.svg-fig svg {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 60mm;
}}

figure.svg-fig figcaption {{
  font-size: 7.8pt;
  font-style: italic;
  color: #5E5650;
  text-align: center;
  margin-top: 1.1mm;
  line-height: 1.28;
}}

figure.svg-fig figcaption strong {{
  font-style: normal;
  font-weight: 600;
  color: #6E2C10;
}}

a {{
  color: #6E2C10;
  text-decoration: none;
  border-bottom: 0.25pt solid #D9C08A;
}}

.footer-note {{
  margin-top: 5mm;
  padding-top: 3mm;
  border-top: 0.6pt solid #A8823A;
  font-size: 8.2pt;
  line-height: 1.42;
  color: #5E5650;
  break-inside: avoid;
}}

table.mini-tbl {{
  width: 100%;
  border-collapse: collapse;
  margin: 2mm 0 2.4mm 0;
  font-size: 7.7pt;
  line-height: 1.28;
  hyphens: none;
}}
table.mini-tbl thead {{
  display: table-header-group;
}}
table.mini-tbl th {{
  background: #FAF6EE;
  color: #6E2C10;
  font-weight: 600;
  text-align: left;
  padding: 1.3mm 1.8mm;
  border-top: 0.7pt solid #A8823A;
  border-bottom: 0.6pt solid #A8823A;
}}
table.mini-tbl td {{
  padding: 1.15mm 1.8mm;
  border-bottom: 0.3pt solid #E3D6BC;
  vertical-align: top;
}}
table.mini-tbl tr {{
  break-inside: avoid;
  page-break-inside: avoid;
}}
"""


def build_html() -> str:
    fig1 = load_svg("fig1_brahmanda_14_lokas.svg")
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig3 = load_svg("fig3_jambudvipa_mapa.svg")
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
  <title>Cosmology of Śrīmad-Bhāgavatam · Questions &amp; Answers</title>
  <style>{build_css()}</style>
</head>
<body>

<header class="title-banner">
  <div class="banner-medallion">
    <img src="{img_uri('cover.jpg')}" alt="Illustration of Bhū-maṇḍala">
  </div>
  <div class="banner-kicker">Simple Edition · Questions &amp; Answers</div>
  <h1 class="banner-title">Cosmology of Śrīmad-Bhāgavatam</h1>
  <p class="banner-subtitle">Twenty progressive questions with color diagrams</p>
  <p class="banner-intro">A direct, readable guide following the natural order in which questions arise: from the two Himalayas, the fourteen planes, rotation, gravity, and Śrīla Prabhupāda's position to the Pāṇḍavas' rule over Jambūdvīpa, compass magnetism, Dhruvaloka, and a review of <em>Sailing to Jambūdvīpa</em>.</p>
</header>

<!-- Q1 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">01</span><h2 class="q-title">How do the Himalayas of the <em>Bhāgavata Purāṇa</em> relate to the Himalayas on India's border?</h2></div>
  <p>In the <em>Śrīmad-Bhāgavatam</em> (Fifth Canto), they are not two unrelated places, but <strong>two scales (one cosmic/subtle and one terrestrial/visible) of the same sacred geographical border</strong>.</p>
  <ul>
    <li><strong>Contrast in size:</strong> in SB 5.16.9, the three ranges south of Ilāvṛta-varṣa (<em>Niṣadha, Hemakūṭa, and Himālaya</em>) stand <strong>10,000 <em>yojanas</em></strong> (~80,000 miles / ~129,000 km high, roughly ten times Earth's diameter). The physical Himalayas run about <strong>2,400 km long</strong> and peak at <strong>8.85 km</strong> (Everest).</li>
    <li><strong>Three direct bridges in the text:</strong> (1) the <em>Alakanandā</em> branch of the Ganges descends from Meru over Hemakūṭa and Himakūṭa, crosses Bhārata-varṣa, and enters the southern salt ocean, which Śrīla Prabhupāda identifies with <strong>Gaṅgā-sāgara</strong> and <strong>Prayāga</strong> (SB 5.17.9); (2) inside Bhārata-varṣa itself appear real mountains and rivers: <strong>Govardhana, Vindhya, Sahya, Citrakūṭa, Yamunā, Godāvarī, Narmadā, Kāverī, Sarayū, Brahmaputra, and Sindhu</strong> (SB 5.19.16–18); (3) in SB 5.4.9, Prabhupāda notes that today the name applies to the stretch from the Himalayas down to Cape Comorin.</li>
    <li><strong>Two keys to the difference:</strong> first, <strong>multidimensional perception</strong> (SB 5.16.10): in <em>Kali-yuga</em> we register only the local physical strip, while the other <em>varṣas</em> operate on subtler levels. Second, <strong>scale projection</strong> (Purāṇic cosmology, Sadāpūta dāsa / Richard L. Thompson): the Indian Himalayas, with sites such as Badarikāśrama, Gaṅgotrī, and Kailāsa, are the visible counterpart and sacred threshold of the cosmic barrier.</li>
  </ul>
  <div class="quote-inline">"The measurements given herein, such as 10,000 <em>yojanas</em> or 100,000 <em>yojanas,</em> should be considered correct because they have been given by Śukadeva Gosvāmī. Our experimental knowledge can neither verify nor disprove the statements of <em>Śrīmad-Bhāgavatam.</em> We should simply hear these statements from the authorities."<span class="cite">SB 5.16.10, purport · <a href="https://vedabase.cc/sb/5/16/10/">vedabase.cc/sb/5/16/10/</a></span></div>
  <figure class="svg-fig">
    {fig4}
    <figcaption><strong>Diagram 1.</strong> Connection between the cosmic Himālaya and the physical Himalayas through the course of the Ganges (<em>Alakanandā</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> the Himalayas on India's border are the visible terrestrial counterpart of the same <em>Himālaya</em> the <em>Bhāgavatam</em> describes on a cosmic scale.</p>
</section>

<!-- Q2 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">02</span><h2 class="q-title">In short, what does the <em>Bhāgavatam</em> say about where we live and the planes of the universe?</h2></div>
  <p>The material universe (<em>brahmāṇḍa</em>) is described not as empty space holding isolated rocks, but as a <strong>hierarchy of fourteen planes (<em>lokas</em>)</strong> ordered by consciousness, karma, and bodily type:</p>
  <ul>
    <li><strong>7 upper planes:</strong> <em>Satyaloka</em> (Brahmaloka), <em>Tapoloka</em>, <em>Janaloka</em>, and <em>Maharloka</em> (which endure through the night of Brahmā); <em>Svarloka</em> (heavenly planets of the demigods); <em>Bhuvarloka</em> (Sun, Moon, stars, and subtle beings such as <em>siddhas, cāraṇas, and yakṣas</em>); and <em>Bhūrloka</em> (Bhū-maṇḍala, the middle plane).</li>
    <li><strong>7 lower planes (<em>bila-svarga</em>, SB 5.24.7):</strong> <em>Atala, Vitala, Sutala, Talātala, Mahātala, Rasātala, and Pātāla</em>, spaced 10,000 <em>yojanas</em> apart (70,000 <em>yojanas</em> total). These are not hells, but opulent subterranean heavens lit by jewels and inhabited by <em>asuras</em> and <em>nāgas</em>.</li>
    <li><strong>Below Pātāla:</strong> the hellish planets (<em>Naraka</em>, ch. 26) and, 30,000 <em>yojanas</em> beneath Pātāla, Ananta Śeṣa resting on the Garbhodaka Ocean.</li>
    <li><strong>Where we live:</strong> Bhū-maṇḍala → <strong>Jambūdvīpa</strong> (central island with golden Mount Sumeru in <em>Ilāvṛta-varṣa</em>) → <strong>Bhārata-varṣa</strong> (southern arc). The other eight <em>varṣas</em> are <em>bhoga-bhūmi</em> ("earthly heavens" of enjoyment); only Bhārata-varṣa is <em>karma-kṣetra</em>, where a brief human life allows one to practice <em>bhakti</em> and leave the cycle of rebirth (SB 5.19.21).</li>
    <li><strong>Outside the universe:</strong> past its seven coverings lie the Causal Ocean (<em>Kāraṇodaka</em>), the effulgence of the <em>Brahmajyoti</em>, and the eternal spiritual world (<em>Vaikuṇṭha</em> and <em>Goloka Vṛndāvana</em>).</li>
  </ul>
  <figure class="svg-fig">
    {fig1}
    <figcaption><strong>Diagram 2.</strong> The fourteen planes inside the cosmic egg (<em>brahmāṇḍa</em>), from Satyaloka down to the Garbhodaka Ocean.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> we live in Bhārata-varṣa, the one middle-plane land where a mix of pleasure and hardship sparks the devotional practice even the demigods aspire to.</p>
</section>

<!-- Q3 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">03</span><h2 class="q-title">Is <em>Bhū-maṇḍala</em> round, spherical, or flat?</h2></div>
  <p><strong>Bhū-maṇḍala is round and flat</strong>: a horizontal circular disc (not a sphere) crossing the middle of a spherical universe. The key is keeping three distinct scales separate:</p>
  <ul>
    <li><strong>Brahmāṇḍa (the universe):</strong> a <strong>sphere</strong> measuring 500 million <em>yojanas</em> across inside.</li>
    <li><strong>Bhū-maṇḍala (<em>maṇḍala</em> = circle/disc):</strong> a <strong>flat horizontal disc</strong> shaped like a lotus, with seven concentric islands and seven oceans (salt water, sugarcane juice, liquor, <em>ghee</em>, milk, yogurt, and sweet water), a bright golden land (SB 5.20.35), and the outer Lokāloka range 125 million <em>yojanas</em> from Sumeru (SB 5.20.38). Śrīla Viśvanātha Cakravartī Ṭhākura computes a 17-<em>lakh</em> (1.7 million <em>yojana</em>) clearance on every side inside the cosmic egg. (Numerical note: SB 5.16.5 states "one million <em>yojanas</em>" for Jambūdvīpa while SB 5.20.2 gives 100,000 <em>yojanas</em>, the standard Purāṇic figure.)</li>
    <li><strong>Bhū-gola (<em>gola</em> = sphere/globe):</strong> our <strong>physical Earth</strong> within Bhārata-varṣa is spherical, as described in the <em>Sūrya-siddhānta</em> (ch. 12) and modern geodesy.</li>
  </ul>
  <figure class="svg-fig">
    {fig2}
    <figcaption><strong>Diagram 3.</strong> The three scales: universal sphere (<em>brahmāṇḍa</em>), flat disc (<em>Bhū-maṇḍala</em>), and spherical planet (<em>bhū-gola</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> a spherical universe, a flat central disc (Bhū-maṇḍala), and inside its southern region, our spherical planet (bhū-gola).</p>
</section>

<!-- Q4 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">04</span><h2 class="q-title">NASA says Earth spins at hundreds of mph; what does the <em>Bhāgavatam</em> say about spin, gravity, and density?</h2></div>
  <p>The answer breaks cleanly into two parts:</p>
  <ul>
    <li><strong>On spin:</strong> in the Fifth Canto, <strong>Bhū-maṇḍala remains fixed</strong> (sustained by Ananta Śeṣa, SB 5.25.2) and the unmoving pivot is <strong>Dhruvaloka</strong> (the Polestar, SB 5.23.2). What moves at immense speed are the Sun (3,400,800 <em>yojanas</em> every 48 minutes atop Mānasottara, SB 5.21.12), the Moon, the planets, and the stars, carried round by time (<em>kāla-cakra</em>).</li>
    <li><strong>On gravity and density:</strong> the <em>Bhāgavatam</em> credits cosmic order neither to blind impersonal gravity nor to the modern "density alone" claim. In SB 5.23.3 it explains that celestial bodies float through air (<em>vāyu</em>), <em>kāla</em>, and karma, like rain-heavy clouds, large <em>śyena</em> eagles, or Boeing aircraft, sustained by Kṛṣṇa's personal energy (BG 15.13).</li>
  </ul>
  <div class="quote-inline">"I enter into each planet, and by My energy they stay in orbit. I become the moon and thereby supply the juice of life to all vegetables."<span class="cite">Bhagavad-gītā As It Is 15.13 · <a href="https://vedabase.cc/bg/15/13/">vedabase.cc/bg/15/13/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> the Fifth Canto depicts a fixed plane with the sky turning around Dhruvaloka, held up by <em>vāyu</em> and Kṛṣṇa's personal energy.</p>
</section>

<!-- Q5 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">05</span><h2 class="q-title">If the luminaries revolve around Earth, can Earth also spin daily?</h2></div>
  <p>By plain geometry, <strong>two independent 24-hour turns cannot happen at once</strong>: if the Sun circled Earth once a day while Earth also spun once a day on its axis, the motions would either add together (12-hour days) or cancel out (permanent daylight on one side, permanent night on the other).</p>
  <p>Classical Indian astronomy (<em>Jyotiṣa</em>) held two ways to frame that same relative rotation: the majority school (<em>Sūrya-siddhānta</em>, Bhāskarācārya) keeps the spherical Earth still and moves the sky via cosmic wind (<em>pravaha-vāyu</em>), while <strong>Āryabhaṭa</strong> (5th century CE, <em>Āryabhaṭīya</em>) proposed that Earth rotates on its axis, like a traveler in a boat watching fixed shore trees sweep backward.</p>
  <figure class="svg-fig">
    {fig5}
    <figcaption><strong>Diagram 4.</strong> Two reference frames (geocentric and inertial) for the same daily relative turn and ~23.5° tilt.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> both cannot turn once every 24 hours; fixed ground with a turning sky and a spinning Earth are two frames for the same relative motion.</p>
</section>

<!-- Q6 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">06</span><h2 class="q-title">Can both coexist? Does Earth have any tiny motion?</h2></div>
  <p><strong>Yes, they can coexist</strong> when one is the daily 24-hour cycle and the other is far slower or smaller:</p>
  <ul>
    <li><strong>Axial precession (<em>ayana-calana</em>):</strong> a slow wobble of Earth's axis taking ~<strong>25,772 years</strong> (~50″ of arc per year; ~1° in a full human lifetime). It produces the <em>ayanāṁśa</em> used in sidereal Vedic astrology.</li>
    <li><strong>Nutation and Chandler wobble:</strong> slight axial tremors covering only a few meters across Earth's surface.</li>
    <li><strong>Continental drift:</strong> tectonic movement of a few centimeters per year.</li>
  </ul>
  <p>Modern physics assigns the daily <strong>15° per hour</strong> turn to Earth (not just to a minor wobble) because of ground-level measurements that never look at the stars: <strong>Foucault's pendulum</strong>, <strong>ring-laser gyroscopes</strong>, and the <strong>Coriolis effect</strong> (opposite hurricane spin in each hemisphere).</p>
  <p class="takeaway"><strong>In one sentence:</strong> a very slow motion of Earth does exist and fits cleanly (<em>ayana-calana</em>); the frames differ over which body carries the 15°/hour.</p>
</section>

<!-- Q7 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">07</span><h2 class="q-title">Does Earth float near cosmic water? Does Ananta Śeṣa hold <em>Bhū-maṇḍala</em> directly? Why do the poles exist?</h2></div>
  <ul>
    <li><strong>Two separate waters:</strong> the saltwater ocean <em>Lavaṇodadhi</em> surrounds Jambūdvīpa on the middle plane (SB 5.20.2). The <strong>Garbhodaka Ocean</strong> lies <strong>100,000 <em>yojanas</em> down</strong> (7 lower worlds × 10,000 <em>yojanas</em> = 70,000 to Pātāla + 30,000 to Ananta Śeṣa, SB 5.24.7 and 5.25.1).</li>
    <li><strong>How Ananta Śeṣa holds it:</strong> the text states both because His support is His <em>Saṅkarṣaṇa</em> energy, not a stone pillar. All of <em>kṣiti-maṇḍalam</em> rests on one of His thousands of hoods like a white mustard seed (SB 5.25.2).</li>
    <li><strong>Why the poles exist:</strong> it is false that the poles never get sunlight. Both the North and South Poles receive <strong>six straight months of sun</strong> and <strong>six months of night</strong>. They freeze because the Sun circles very low, skimming the horizon with weak slanted heat. The cause is the relative ~23.5° tilt across the annual <em>uttarāyaṇa</em> / <em>dakṣiṇāyana</em> cycle (SB 5.21.4), producing the six-month day and night of the demigods.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> Ananta Śeṣa holds everything energetically above the Garbhodaka Ocean (not <em>Lavaṇodadhi</em>), and the poles get six months of low sun from the ~23.5° tilt.</p>
</section>

<!-- Q8 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">08</span><h2 class="q-title">Is <em>bhū-gola</em> tilted? What is its exact shape?</h2></div>
  <p>In Sanskrit, <em>gola</em> means sphere or globe. In SB 5.20.38 it applies on a cosmic scale to the sphere tied to Bhū-maṇḍala; in the <em>Sūrya-siddhānta</em> (ch. 12, <em>Bhūgolādhyāya</em>) it names <strong>our spherical planet</strong> directly.</p>
  <p>Modern geodesy measures Earth as an <strong>oblate spheroid</strong>: the equatorial radius (~6,378 km) exceeds the polar radius (~6,357 km) by 21 km, barely <strong>0.33%</strong> (invisible to the naked eye from space).</p>
  <p>As for tilt, the relative angle between Earth's equator and the Sun's annual path is always <strong>~23.5°</strong>. The <em>Bhāgavatam</em> and <em>Sūrya-siddhānta</em> set the axis vertical and tilt the solar orbit (24° in classical tables); modern astronomy keeps the ecliptic flat and tilts Earth's axis <strong>23.44°</strong>.</p>
  <p class="takeaway"><strong>In one sentence:</strong> <em>bhū-gola</em> is almost a perfect sphere (0.33% flattening), and ~23.5° is the same angle seen from two reference frames.</p>
</section>

<!-- Q9 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">09</span><h2 class="q-title">If the "law of gravity" is not a blind law, why don't people in Australia fall off?</h2></div>
  <p>Centuries before Newton, Indian astronomer <strong>Bhāskarācārya</strong> (<em>Siddhānta-śiromaṇi</em>, 12th century) explained that on a sphere floating in space there is no outside cosmic "down" to fall toward. <strong>"Down" always points toward Earth's center</strong>, and "up" toward the open sky, by an attractive power called <strong><em>ākarṣaṇa-śakti</em></strong>.</p>
  <p>When Śrīla Prabhupāda criticizes "the laws of gravity" in SB 5.23.3, he does not deny that a stone drops to the ground in Sydney; he rejects explaining cosmic order as a blind impersonal law divorced from Kṛṣṇa.</p>
  <figure class="svg-fig">
    {fig6}
    <figcaption><strong>Diagram 5.</strong> At any point on the sphere (Spain, India, or Australia), "down" aims toward the center via <em>ākarṣaṇa-śakti</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> nobody stands upside down in Australia because on a sphere "down" always points toward Earth's center (<em>ākarṣaṇa-śakti</em>).</p>
</section>

<!-- Q10 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">10</span><h2 class="q-title">Flat-earthers talk about density (tangerines in water, butterflies…): what do they mean, and is that <em>ākarṣaṇa-śakti</em>?</h2></div>
  <ul>
    <li><strong>The tangerine:</strong> unpeeled it floats because porous skin traps air, making it less dense than water; peeled it sinks. From this they claim gravity does not exist, only density. The flaw is plain: <strong>density (g/cm³) has no direction</strong>. For water to push lighter objects upward (Archimedes' principle), a downward pull must act first.</li>
    <li><strong>Butterflies:</strong> they argue that a force able to hold down oceans would crush a butterfly. Yet attraction scales with each object's mass: huge on an ocean, half a gram on a half-gram butterfly, whose wings easily lift it by pushing air (the same principle of flight noted in SB 5.23.3).</li>
    <li><strong>Is that <em>ākarṣaṇa-śakti</em>?</strong> <strong>No, it is the opposite.</strong> <em>Ākarṣaṇa</em> means "attraction" (the same Sanskrit root as <em>Saṅkarṣaṇa</em> and <em>Kṛṣṇa</em>) toward Earth's center: the classical term for gravity, not buoyancy.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> buoyancy needs a downward pull; <em>ākarṣaṇa-śakti</em> names that attraction, not the "density alone" claim.</p>
</section>

<!-- Q11 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">11</span><h2 class="q-title">What happens in the layered density jar experiment?</h2></div>
  <p>In a density tower (honey, dish soap, water, oil, and alcohol, holding a screw, grape, plastic cap, and cork), every item settles in its own layer. The decisive question is simple: <strong>why does honey go to the bottom of the glass instead of a side wall or the top?</strong></p>
  <p>Because a downward force pulls every liquid at once: 1 cm³ of honey weighs more than 1 cm³ of oil, so honey displaces oil upward. Two direct tests confirm this: inside a <strong>horizontal centrifuge</strong>, honey moves <strong>outward toward the rim</strong>; and in <strong>free fall</strong> (parabolic flight or orbit), the liquids keep the exact same density yet <strong>stop separating into vertical layers</strong> and float as spheres.</p>
  <figure class="svg-fig">
    {fig7}
    <figcaption><strong>Diagram 6.</strong> The same density tower under vertical pull, horizontal centrifuge, and free fall.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> density sets the order in line; attraction (gravity or <em>ākarṣaṇa-śakti</em>) sets which way the line points.</p>
</section>

<!-- Q12 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">12</span><h2 class="q-title">Ultimately, what was Śrīla Prabhupāda's position on whether Earth is flat or round?</h2></div>

  <div class="proj-box">
    <div class="proj-label">Illustrative projection · Not a verbatim quote (documented quotes appear below)</div>
    <p style="margin:0;font-style:italic;">"Just see! Modern scientists change their theory every day: first they say the world is flat, then they say it is round like a ball, and tomorrow they will say something else. Why should we depend on the defective senses of these rascals? In the Fifth Canto of <em>Śrīmad-Bhāgavatam</em>, the universe is not described as a ball floating in empty space, but as Bhū-maṇḍala, shaped like a vast disc or lotus flower four billion miles across. The Earth we live on is only a small part of Jambūdvīpa. So we do not accept the materialistic propaganda of NASA or the globe theorists; we accept the authoritative description given by Śukadeva Gosvāmī and Śrīla Viśvanātha Cakravartī Ṭhākura. It is <em>acintya</em>, inconceivable to tiny human brains."</p>
  </div>

  <div class="sub-label">Core principle and reasoning</div>
  <p>Śrīla Prabhupāda's stance on the shape of the Earth does not fit cleanly into the modern false dichotomy "flat Earth versus globe." He stayed strictly within the Vedic cosmology of the Fifth Canto of <em>Śrīmad-Bhāgavatam</em>, which depicts the universe through <strong>Bhū-maṇḍala</strong>: a vast, multi-tiered disc spanning 500 million <em>yojanas</em> (four billion miles) across, with concentric oceans and islands (including Jambūdvīpa) around Mount Sumeru (SB 5.20.38).</p>
  <p>Prabhupāda rejected both Western materialistic science (which presents a small ball spinning alone in empty space) and sentimental speculation. He often noted that modern scientists revise their claims constantly and cannot be trusted as final authorities (<em>770705dcvrn</em>). When disciples tried to pin a simple "flat Earth" or "globe" label onto Vedic geography, he answered that universal creation is <strong><em>acintya</em></strong> (inconceivable) to mortal senses and must be received through <em>śāstra</em> (scriptural authority), not mundane empiricism. Though the <em>Bhāgavatam</em> describes Bhū-maṇḍala as a circular disc rather than a globe orbiting the Sun, Prabhupāda's main insistence was to reject modern materialistic cosmography in favor of Kṛṣṇa-conscious science.</p>

  <div class="sub-label">What Śrīla Prabhupāda taught directly (documented quotes)</div>
  <div class="quote-inline">"Formerly they were under the impression the world is flat. And now they are saying round. So what they'll say after few years?"<span class="cite">Conversation in Vṛndāvana, July 5, 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <div class="quote-inline">Śrīla Prabhupāda: "Everything you conceived, that is wrong."<br>Bhakti-prema: "Yes. Very good point."<br>Śrīla Prabhupāda: "Yes. Therefore inconceivable."<span class="cite">Conversation in Vṛndāvana, July 5, 1977 · <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a></span></div>
  <div class="quote-inline">"Learned scholars who are free from mistakes, illusions and propensities to cheat have thus described the planetary systems and their particular symptoms, measurements and locations. With great deliberation, they have established the truth that the distance between Sumeru and the mountain known as Lokāloka is one fourth of the diameter of the universe—or, in other words, 125,000,000 yojanas [1 billion miles]."<span class="cite">SB 5.20.38 · <a href="https://vedabase.cc/sb/5/20/38/">vedabase.cc/sb/5/20/38/</a></span></div>
  <div class="quote-inline">"In this verse it is stated that the planetary system known as Bhū-maṇḍala extends to the limits of the sunshine. According to modern science, the sunshine reaches earth from a distance of 93,000,000 miles. If we calculate according to this modern information, 93,000,000 miles can be considered the radius of Bhū-maṇḍala."<span class="cite">SB 5.16.1, purport · <a href="https://vedabase.cc/sb/5/16/1/">vedabase.cc/sb/5/16/1/</a></span></div>

  <div class="honesty-note"><strong>Note on scope and honesty:</strong> only the referenced quotations represent documented words and purports of Śrīla Prabhupāda (1944–1977). The opening box is an illustrative projection of his characteristic tone and voice. How ISKCON artists, scholars, and scientists should model Bhū-maṇḍala became a central topic in the final months of his manifest <em>līlā</em> in 1977, when he urged disciples to study the Fifth Canto carefully and recognize the limits of human perception before the authority of the <em>Bhāgavatam</em>.</div>

  <figure class="svg-fig">
    {fig8}
    <figcaption><strong>Diagram 7.</strong> Contrast between the polarized modern debate and Śrīla Prabhupāda's method (<em>śāstra</em>, <em>Bhū-maṇḍala</em>, and <em>acintya</em>).</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> past simple labels, Śrīla Prabhupāda placed Śukadeva Gosvāmī's authority and <em>acintya</em> above shifting scientific theories.</p>
</section>

<!-- Q13 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">13</span><h2 class="q-title">What exactly did the Pāṇḍavas and Mahārāja Parīkṣit rule? <em>Bhū-gola</em>, <em>Jambūdvīpa</em>, or all seven islands?</h2></div>
  <p>The <em>Śrīmad-Bhāgavatam</em> distinguishes two scales of sovereignty: <strong>Mahārāja Priyavrata</strong> (in a far earlier age) formed and ruled all <strong>seven islands</strong> (<em>sapta-dvīpa</em>) of Bhū-maṇḍala, assigning one to each of his seven sons (SB 5.1.31–33). At the close of Dvāpara-yuga, <strong>Mahārāja Yudhiṣṭhira</strong>, the Pāṇḍavas, and <strong>Mahārāja Parīkṣit</strong> held direct sovereignty over <strong>Jambūdvīpa</strong> and its <em>varṣas</em>.</p>
  <div class="quote-inline">"News even reached the celestial planets about Mahārāja Yudhiṣṭhira's worldly possessions, the sacrifices by which he would attain a better destination, his queen, his stalwart brothers, his extensive land, his sovereignty over the planet earth, and his fame, etc."<span class="cite">SB 1.12.5 · <a href="https://vedabase.cc/sb/1/12/5/">vedabase.cc/sb/1/12/5/</a></span></div>
  <div class="quote-inline">"Mahārāja Parīkṣit then conquered all parts of the earthly planet—Bhadrāśva, Ketumāla, Bharata, the Northern portion of Kurujāṅgala, Kimpuruṣa, etc.—and exacted tributes from their respective rulers."<span class="cite">SB 1.16.12 · <a href="https://vedabase.cc/sb/1/16/12/">vedabase.cc/sb/1/16/12/</a></span></div>
  <div class="sub-label">The nine <em>varṣas</em> of Jambūdvīpa and eight boundary ranges (SB 5.16.6–10, 5.17–19)</div>
  <p>Jambūdvīpa spans 100,000 <em>yojanas</em> across (~800,000 miles; SB 5.1.33, 5.16.7). At its center (Ilāvṛta-varṣa) rises golden <strong>Mount Sumeru</strong> (100,000 <em>yojanas</em> tall, 16,000 below ground and 84,000 above, 32,000 wide at its summit), crowned by Brahmā's golden city (<em>Śātakaumbhī</em>, SB 5.16.28). North of Ilāvṛta stand <em>Nīla, Śveta, and Śṛṅgavān</em>; south stand <em>Niṣadha, Hemakūṭa, and Himālaya</em>; west and east stand <em>Mālyavān and Gandhamādana</em>.</p>
  <table class="mini-tbl">
    <thead><tr><th><em>Varṣa</em></th><th>Position (from Sumeru)</th><th>Chief devotee</th><th>Form of the Lord</th><th>Ref.</th></tr></thead>
    <tbody>
      <tr><td><strong>Ilāvṛta-varṣa</strong></td><td>Center (around Sumeru)</td><td>Lord Śiva</td><td>Saṅkarṣaṇa</td><td><a href="https://vedabase.cc/sb/5/17/16/">SB 5.17.16</a></td></tr>
      <tr><td><strong>Bhadrāśva-varṣa</strong></td><td>East (beyond Gandhamādana)</td><td>Bhadraśravā</td><td>Hayaśīrṣa / Hayagrīva</td><td><a href="https://vedabase.cc/sb/5/18/1/">SB 5.18.1</a></td></tr>
      <tr><td><strong>Hari-varṣa</strong></td><td>South (beyond Niṣadha)</td><td>Prahlāda Mahārāja</td><td>Nṛsiṁhadeva</td><td><a href="https://vedabase.cc/sb/5/18/7/">SB 5.18.7</a></td></tr>
      <tr><td><strong>Ketumāla-varṣa</strong></td><td>West (beyond Mālyavān)</td><td>Lakṣmīdevī &amp; Saṁvatsara</td><td>Kāmadeva (Pradyumna)</td><td><a href="https://vedabase.cc/sb/5/18/15/">SB 5.18.15</a></td></tr>
      <tr><td><strong>Ramyaka-varṣa</strong></td><td>North (beyond Nīla)</td><td>Vaivasvata Manu</td><td>Matsya</td><td><a href="https://vedabase.cc/sb/5/18/24/">SB 5.18.24</a></td></tr>
      <tr><td><strong>Hiraṇmaya-varṣa</strong></td><td>North (beyond Śveta)</td><td>Aryamā</td><td>Kūrma</td><td><a href="https://vedabase.cc/sb/5/18/29/">SB 5.18.29</a></td></tr>
      <tr><td><strong>Uttarakuru-varṣa</strong></td><td>Far north (beyond Śṛṅgavān)</td><td>Bhūmi (Mother Earth)</td><td>Varāha</td><td><a href="https://vedabase.cc/sb/5/18/34/">SB 5.18.34</a></td></tr>
      <tr><td><strong>Kimpuruṣa-varṣa</strong></td><td>South (Hemakūṭa–Himālaya)</td><td>Hanumān</td><td>Śrī Rāmacandra</td><td><a href="https://vedabase.cc/sb/5/19/1/">SB 5.19.1</a></td></tr>
      <tr><td><strong>Bhārata-varṣa</strong></td><td>Far south (south of Himālaya)</td><td>Nārada Muni &amp; residents</td><td>Nara-Nārāyaṇa</td><td><a href="https://vedabase.cc/sb/5/19/9/">SB 5.19.9</a></td></tr>
    </tbody>
  </table>
  <figure class="svg-fig">
    {fig3}
    <figcaption><strong>Diagram 8.</strong> Layout of the nine <em>varṣas</em> and eight boundary ranges of Jambūdvīpa around Mount Sumeru.</figcaption>
  </figure>
  <div class="sub-label">The seven concentric islands of Bhū-maṇḍala to Lokāloka (SB 5.1.32–33, 5.20)</div>
  <p>Each island doubles the width of the previous one and is ringed by an ocean of equal width. Beyond the fresh-water ocean lie an inhabited zone, the mirror-like golden land (<em>Kāñcanī-bhūmi</em>, SB 5.20.35), and <strong>Lokāloka Mountain</strong>, the outer border of sunlight (SB 5.20.34, 5.20.37–38).</p>
  <table class="mini-tbl">
    <thead><tr><th>#</th><th>Island (<em>dvīpa</em>)</th><th>Width (<em>yojanas</em>)</th><th>Surrounding ocean</th><th>Son of Priyavrata</th><th>Worship of Viṣṇu via</th></tr></thead>
    <tbody>
      <tr><td>1</td><td><strong>Jambūdvīpa</strong></td><td>100,000</td><td>Salt water (<em>kṣāroda</em>)</td><td>Āgnīdhra</td><td>Direct forms of Nārāyaṇa</td></tr>
      <tr><td>2</td><td><strong>Plakṣadvīpa</strong></td><td>200,000</td><td>Sugarcane juice (<em>ikṣu-rasoda</em>)</td><td>Idhmajihva</td><td>Sūrya (Sun) · SB 5.20.3–5</td></tr>
      <tr><td>3</td><td><strong>Śālmalīdvīpa</strong></td><td>400,000</td><td>Liquor (<em>suroda</em>)</td><td>Yajñabāhu</td><td>Soma (Moon) · SB 5.20.7, 11</td></tr>
      <tr><td>4</td><td><strong>Kuśadvīpa</strong></td><td>800,000</td><td>Ghee (<em>ghṛtoda</em>)</td><td>Hiraṇyaretā</td><td>Agni (fire) · SB 5.20.13, 16</td></tr>
      <tr><td>5</td><td><strong>Krauñcadvīpa</strong></td><td>1,600,000</td><td>Milk (<em>kṣīroda</em>)</td><td>Ghṛtapṛṣṭha</td><td>Varuṇa (water) · SB 5.20.18, 22</td></tr>
      <tr><td>6</td><td><strong>Śākadvīpa</strong></td><td>3,200,000</td><td>Yogurt (<em>dadhi-maṇḍoda</em>)</td><td>Medhātithi</td><td>Vāyu (air) · SB 5.20.24, 27</td></tr>
      <tr><td>7</td><td><strong>Puṣkaradvīpa</strong></td><td>6,400,000</td><td>Fresh water (<em>śuddhoda</em>)</td><td>Vītihotra</td><td>Brahmā · SB 5.20.29, 32</td></tr>
    </tbody>
  </table>
  <p class="takeaway"><strong>In one sentence:</strong> Priyavrata divided and ruled all seven islands of Bhū-maṇḍala; Yudhiṣṭhira and Parīkṣit ruled Jambūdvīpa and its <em>varṣas</em> through tribute (<em>balim</em>).</p>
</section>

<!-- Q14 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">14</span><h2 class="q-title">Are the other <em>varṣas</em> and islands "subtle places invisible in Kali-yuga"?</h2></div>
  <p>In casual speech people often put it that way, but two textual distinctions keep things clear:</p>
  <ul>
    <li><strong>Not mental or ghostly realms:</strong> the <em>Bhāgavatam</em> calls them <strong><em>bhaumāni svarga-padāni</em></strong> ("heavenly places on earth," SB 5.17.11). In those eight <em>varṣas</em>, inhabitants have real, refined bodies, live <strong>10,000 years</strong> with the strength of ten thousand elephants amid flowering gardens and lakes, and conceive one child at the end of life (SB 5.17.12–13). In outer islands like Plakṣadvīpa they live 1,000 years (SB 5.20.3–4).</li>
    <li><strong>Textual honesty on "invisible in Kali-yuga":</strong> no verse in <em>Śrīmad-Bhāgavatam</em> literally says "the Pāṇḍavas ruled subtle dimensions sealed in Kali-yuga." That phrasing is a modern interpretive synthesis (used by scholars such as Sadāpūta dāsa). What the text actually states are four facts: (1) Yudhiṣṭhira and Parīkṣit ruled Jambūdvīpa (SB 1.12.5, 1.16.12); (2) the other eight <em>varṣas</em> are <em>bhauma-svarga</em> (SB 5.17.11–12); (3) up through Parīkṣit there were interplanetary communications and demigods became visible at his sacrifices (SB 1.16.3, 1.19.18), while "no forceful entrance is allowed" to higher planes (SB 1.12.5, purport); (4) Kali-yuga erodes human qualification (SB 1.15.45, 1.1.10).</li>
    <li><strong>Real tension between Canto 1 and Canto 5:</strong> in Canto 1 (written in India, 1962–1965), Śrīla Prabhupāda glosses <em>jambū-dvīpa</em> as "the globe or planet of our residence" (SB 1.12.5) and calls the <em>varṣas</em> "continents in the modern geographical context" (SB 1.16.12, linking <em>Ilāvṛta</em> with the Mediterranean and <em>Kimpuruṣa</em> with Nepal, Bhutan, Tibet, and China). In Canto 5 (1975) he follows the Purāṇic scale of 100,000 <em>yojanas</em>. The two-scale projection hypothesis attempts to bridge both, though neither the <em>Bhāgavatam</em> nor Prabhupāda explicitly states that formula.</li>
  </ul>
  <div class="quote-inline">"No forceful entrance is allowed there. The tiny material scientists and engineers who have discovered vehicles to travel over a few thousand miles in outer space will not be allowed entrance. That is not the way to reach the better planets. One must qualify himself to enter into such happy planets by sacrifice and service."<span class="cite">SB 1.12.5, purport · <a href="https://vedabase.cc/sb/1/12/5/">vedabase.cc/sb/1/12/5/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> they are real, elevated earthly planes (<em>bhauma-svarga</em>), not mental worlds; calling them "invisible in Kali-yuga" is an interpretive synthesis, not a verbatim quote.</p>
</section>

<!-- Q15 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">15</span><h2 class="q-title">How could Mahārāja Parīkṣit rule those planes if he seemed an ordinary earthly king?</h2></div>
  <ul>
    <li><strong>He was not an "inferior being":</strong> Vedic stature depends on Kṛṣṇa consciousness, not lifespan or luxury. Sūta Gosvāmī calls him a <strong><em>mahā-bhāgavata</em></strong> (first-class devotee, SB 1.16.1). Demigods became visible to common people at his horse sacrifices (SB 1.16.3) and showered flowers while beating celestial drums as he fasted until death (SB 1.19.18).</li>
    <li><strong>All of Jambūdvīpa belongs to <em>Bhūrloka</em>:</strong> the eight <em>varṣas</em> are called <em>bhauma-svarga</em> ("heavenly places on earth," SB 5.17.11) because they lie within the middle plane, not in Svargaloka. In ruling them, Yudhiṣṭhira and Parīkṣit acted as emperors (<em>samrāṭ</em>) of the earthly plane, following Priyavrata, Āgnīdhra, and Pṛthu.</li>
    <li><strong>Tribute sovereignty (<em>balim</em>):</strong> in his lecture on SB 1.16.12 (<a href="https://vedabase.cc/transcripts/740109sbla/">740109sbla</a>, Jan. 9, 1974), Prabhupāda explains that the emperor did not replace local rulers or manage every nation like a modern state: he confirmed they kept <em>dharma</em> and collected a token tribute of recognition.</li>
    <li><strong>Spiritual rank of Bhārata-varṣa:</strong> even the demigods aspire for human birth in Bhārata-varṣa because it is the <em>karma-kṣetra</em> where mixed modes awaken the wish for liberation and make <em>bhakti-yoga</em> accessible (SB 5.19.19–21).</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> Parīkṣit was not a weak mortal ruling superiors, but a <em>mahā-bhāgavata</em> honored by the demigods exercising tribute sovereignty over <em>Bhūrloka</em>.</p>
</section>

<!-- Q16 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">16</span><h2 class="q-title">Why does a compass always point north? What do the <em>Vedas</em> and Sanskrit treatises say about magnetism?</h2></div>
  <p><strong>Neither the <em>Vedas</em>, <em>Śrīmad-Bhāgavatam</em>, the <em>Purāṇas</em>, nor the <em>Sūrya-siddhānta</em> explain why a magnetic compass points north.</strong> Claiming that scripture says "the compass points to Mount Meru" is modern speculation.</p>
  <ul>
    <li><strong>Lodestone (<em>ākarṣa</em>) in the <em>Bhāgavatam</em>:</strong> the text uses iron attracted by a magnet as a familiar example showing that all material motion follows a higher will, Kṛṣṇa's energy (SB 4.11.17, 5.18.38, and 7.5.14).</li>
    <li><strong>Classical Sanskrit treatises:</strong> the <em>Suśruta-saṁhitā</em> and alchemical works such as <em>Rasaratna-samuccaya</em> call a magnet <em>ayaskānta</em> ("iron-lover"), <em>cumbaka</em> ("kisser/attractor"), or <em>kāntaloha</em>, listing five grades (<em>bhramaka, cumbaka, karṣaka, drāvaka, and romakānta</em>). The 11th-century <em>Yuktikalpataru</em> warns against iron nails in ocean ships because magnetic sea rocks might pull them. Medieval maritime records (such as the 13th-century <em>Kanz al-Tujjār</em>) mention an iron fish floated in oil (<em>matsya-yantra</em>); in the <em>Purāṇas</em>, that term denotes a sacred <em>Vāstu</em> diagram, not a compass.</li>
    <li><strong>What Śrīla Prabhupāda said about the compass:</strong> on July 3, 1977 in Vṛndāvana (<a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a>), when Tamāla Kṛṣṇa brought up airplanes flying by compass, Prabhupāda did not reject the instrument; he said it works within our conditioned estimate, under a superior power.</li>
  </ul>
  <div class="quote-inline">"My dear Dhruva, the Supreme Personality of Godhead is uncontaminated by the material modes of nature. He is the remote cause of the creation of this material cosmic manifestation. When He gives the impetus, many other causes and effects are produced, and thus the whole universe moves, just as iron moves by the integrated force of a magnet."<span class="cite">SB 4.11.17 · <a href="https://vedabase.cc/sb/4/11/17/">vedabase.cc/sb/4/11/17/</a></span></div>
  <div class="quote-inline">Tamāla Kṛṣṇa: "So something's wrong with their instrument. When they fly from Los Angeles and their compass..."<br>Śrīla Prabhupāda: "Nothing is wrong. From their estimate it is all right. But there is superior power."<span class="cite">Conversation in Vṛndāvana, July 3, 1977 · <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> the <em>Vedas</em> cite magnets to show Kṛṣṇa drives matter, not to explain compasses; Prabhupāda accepted the compass works within our limited sphere.</p>
</section>

<!-- Q17 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">17</span><h2 class="q-title">What lies north of <em>bhū-gola</em>? Is its North Pole magnetic? How is Earth's magnetism understood?</h2></div>
  <ul>
    <li><strong>In Jambūdvīpa (Fifth Canto):</strong> going north from Bhārata-varṣa you cross Himālaya, Kimpuruṣa-varṣa, Hemakūṭa, Hari-varṣa, Niṣadha, and Ilāvṛta-varṣa with golden <strong>Sumeru</strong>; farther north lie Nīla, Ramyaka, Śveta, Hiraṇmaya, Śṛṅgavān, and Uttarakuru (SB 5.16.7–9). Overhead along that axis shines <strong>Dhruvaloka</strong> (SB 5.23.2).</li>
    <li><strong>In the <em>Sūrya-siddhānta</em> (ch. 12–13):</strong> speaking of the terrestrial sphere (<em>bhū-gola</em>), the North Pole (called <em>Meru</em> there) is the geometric end of the axis directly beneath the Pole Star (<em>Dhruva</em>); the South Pole is <em>Baḍavānala</em>. <strong>No Vedic text calls it a magnetic pole.</strong></li>
    <li><strong>Understanding <em>bhū-gola</em>'s magnetism:</strong> two compatible levels apply. Physically (the <em>how</em>), the geomagnetic field is a real property of <em>prakṛti</em> roughly aligned with the north–south axis (consistent with Prabhupāda's "Nothing is wrong"). Causally (the ultimate <em>why</em>), all natural attraction (<em>ākarṣa</em>, SB 4.11.17, 7.5.14) is sustained by Kṛṣṇa's energy.</li>
  </ul>
  <p class="takeaway"><strong>In one sentence:</strong> <em>bhū-gola</em>'s Vedic North Pole is celestial (aligned with Dhruva), not magnetic; measured magnetism is a real property of <em>prakṛti</em> upheld by Kṛṣṇa.</p>
</section>

<!-- Q18 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">18</span><h2 class="q-title">If a compass points north, why doesn't it point to Meru? And why does it still work for us?</h2></div>
  <ul>
    <li><strong>The magnetic pole moves; Meru is fixed:</strong> a compass does not track the fixed geographic/celestial North Pole, but the <strong>magnetic North Pole</strong>, currently offset by hundreds of kilometers and drifting ~40–50 km per year from Canada toward Siberia (over 2,000 km in the past century).</li>
    <li><strong>Meru is gold, not a magnet:</strong> the <em>Bhāgavatam</em> describes Sumeru as made of pure gold (SB 5.16.7), which is non-magnetic. Bring a small magnet near a compass and the needle turns away at once: it tracks the local magnetic field of <em>bhū-gola</em>.</li>
    <li><strong>Why it still guides us:</strong> in mid and low latitudes the offset (<em>magnetic declination</em>) is small (0°–2° across Spain today), so it works fine for hiking. Ships and aircraft apply published declination corrections updated every few years. Near the geographic poles, compasses <strong>stop being reliable</strong> and may point east, west, or south; gyros and GPS take over there.</li>
  </ul>
  <figure class="svg-fig">
    {fig9}
    <figcaption><strong>Diagram 9.</strong> Difference between the fixed celestial axis (Meru / Dhruva), the drifting magnetic pole of <em>bhū-gola</em>, and the European myth of <em>Rupes Nigra</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> the needle follows <em>bhū-gola</em>'s moving magnetic field (not Meru), and stays useful because declination is small away from the poles.</p>
</section>

<!-- Q19 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">19</span><h2 class="q-title">Does Dhruvaloka move? Does <em>Rupes Nigra</em> exist in Vedic thought?</h2></div>
  <ul>
    <li><strong>Dhruvaloka is immovable:</strong> the Sanskrit word <em>dhruva</em> literally means "fixed, unmoving." SB 5.23.2 calls it the central pivot around which the Sun, Moon, planets, and stars revolve, driven by the time factor (<em>kāla</em>) like bulls yoked to a threshing post (SB 5.23.3). In observational astronomy, visible Polaris slowly drifts relative to the north celestial pole over millennia due to axial precession, while in the <em>Bhāgavatam</em> Dhruvaloka remains fixed throughout the <em>kalpa</em>.</li>
    <li><strong><em>Rupes Nigra</em> is not Vedic:</strong> that magnetic "Black Rock" at the North Pole comes solely from medieval and Renaissance European cartography (the 14th-century <em>Inventio Fortunata</em> and Gerardus Mercator's Arctic maps of 1569 and 1595). Internet memes confuse it with Mount Sumeru because of a loose circular layout, but Sumeru is pure gold (SB 5.16.7) and no Sanskrit text calls it black rock or a magnet.</li>
  </ul>
  <div class="quote-inline">"Established by the supreme will of the Supreme Personality of Godhead, the polestar, which is the planet of Mahārāja Dhruva, constantly shines as the central pivot for all the stars and planets. The unsleeping, invisible, most powerful time factor causes these luminaries to revolve around the polestar without cessation."<span class="cite">SB 5.23.2 · <a href="https://vedabase.cc/sb/5/23/2/">vedabase.cc/sb/5/23/2/</a></span></div>
  <p class="takeaway"><strong>In one sentence:</strong> Dhruvaloka is the fixed pivot of the <em>Bhāgavatam</em>, and <em>Rupes Nigra</em> is a 16th-century European map myth unrelated to the <em>Vedas</em>.</p>
</section>

<!-- Q20 -->
<section class="qa-block">
  <div class="q-header"><span class="q-num">20</span><h2 class="q-title">Critical review: does <em>Sailing to Jambūdvīpa</em> (<em>iskcon-truth.com</em>) hold up?</h2></div>
  <p>In <em>Sailing to Jambūdvīpa</em> (Part 1, 2015), Māyeśvara dāsa argues that the <em>Bhāgavatam</em> backs modern flat Earth theory and that the rest of Bhārata-varṣa and Jambūdvīpa can be reached by ship. Two points stand: in the Fifth Canto Bhū-maṇḍala is a flat circular disc, and drawing a blue ball floating directly atop the salt ocean (as in one <em>Vedic Cosmos</em> animation) is a debatable graphic choice. Beyond that, the essay fails on <strong>seven concrete grounds</strong>:</p>
  <ol style="margin:0.8mm 0 2mm 0;padding-left:5mm;font-size:9.3pt;line-height:1.36;">
    <li style="margin-bottom:1.1mm;"><strong>Self-refutation via <em>Golādhyāya</em>:</strong> he cites Prabhupāda's purport to CC Antya 2.10, which quotes <em>Siddhānta-śiromaṇi</em>, ch. 1 (<em>Golādhyāya</em>). That title literally means "Chapter on the Sphere": the very treatise listing the nine <em>khaṇḍas</em> teaches that Earth is a sphere held by <em>ākarṣaṇa-śakti</em> and refutes flat-Earth appearances by its wide circumference.</li>
    <li style="margin-bottom:1.1mm;"><strong>Selective omission of Śrīla Prabhupāda:</strong> he leaves out SB 1.12.5's word-for-word gloss of <em>jambū-dvīpa</em> ("the globe or planet of our residence"), SB 1.16.12 calling the <em>varṣas</em> "continents," Prabhupāda's own words "No, about this earth globe" in the 1977 dialogue he quotes, and July 5, 1977 (<em>770705dcvrn</em>), rejecting simple "flat" and "round" labels for <em>acintya</em>.</li>
    <li style="margin-bottom:1.1mm;"><strong>Clash with 2015 flat Earth models:</strong> internet flat Earth places the Arctic at the center with a tiny Sun (~32 mi wide) ~3,000 mi overhead. The <em>Bhāgavatam</em> centers on Sumeru in Ilāvṛta-varṣa, puts Bhārata-varṣa at the southern rim, and sets a solar orbit of <strong>95,100,000 <em>yojanas</em></strong> atop Mānasottara (SB 5.21.7).</li>
    <li style="margin-bottom:1.1mm;"><strong>Observable proofs without NASA:</strong> sphericity was measured 2,000 years before NASA. Opposite celestial poles (counter-clockwise north, clockwise south), true 0° sunsets, the December Antarctic midnight sun, and direct Sydney–Santiago flights (~12.5 h) contradict a single flat disc.</li>
    <li style="margin-bottom:1.1mm;"><strong>"Sailing" contradicts its own quote:</strong> the <em>Mārkaṇḍeya Purāṇa</em> passage he cites calls the nine divisions "mutually inaccessible" (and he admits he is unsure how to read that). No physical 80,000-mile Himālaya blocks commercial flights over the 8.85 km Everest.</li>
    <li style="margin-bottom:1.1mm;"><strong>Misreading the Pāṇḍavas' pilgrimage (<em>Vana Parva</em>):</strong> he concedes the Pāṇḍavas were superhuman figures guided by Lomaśa Muni and that Arjuna even visited Indraloka; their travels do not prove ordinary ships can sail to those <em>varṣas</em> today.</li>
    <li style="margin-bottom:1.1mm;"><strong>Overreading the 1977 Varāhadeva dialogue:</strong> that exchange settled only what Varāha lifted in SB 3.13.41 (<em>Bhū-maṇḍala</em> / <em>Bhūmi</em>), never endorsing internet flat-Earth theory.</li>
  </ol>
  <figure class="svg-fig">
    {fig10}
    <figcaption><strong>Diagram 10.</strong> Side-by-side contrast of <em>Sailing to Jambūdvīpa</em> (2015 flat Earth), classical Indian astronomy, and <em>Śrīmad-Bhāgavatam</em>.</figcaption>
  </figure>
  <p class="takeaway"><strong>In one sentence:</strong> reducing Bhū-maṇḍala to an ordinary flat disc reachable by ship contradicts observable astronomy, the <em>Golādhyāya</em>, and the Fifth Canto itself.</p>
</section>

<footer class="footer-note">
  <strong>Verified sources:</strong> all scriptural quotes reproduce verbatim the original English editions at <a href="https://vedabase.cc/">vedabase.cc</a> (<em>BG 15.13; CC Antya 2.10; SB 1.1.10, 1.12.5, 1.15.45, 1.16.1, 1.16.3, 1.16.12, 1.19.18, 3.13.34, 4.11.17, 5.1.31–33, 5.4.9, 5.16.1, 5.16.4–10, 5.16.28, 5.17.9, 5.17.11–14, 5.17.16, 5.18.1, 5.18.7, 5.18.15, 5.18.24, 5.18.29, 5.18.34, 5.18.38, 5.19.1, 5.19.9, 5.19.16–21, 5.20.2–38, 5.21.4, 5.21.7–9, 5.21.12, 5.22.2, 5.23.1–3, 5.24.7, 5.25.1–2, 7.5.14</em>) and the transcripts at <a href="https://vedabase.cc/transcripts/740109sbla/">740109sbla</a>, <a href="https://vedabase.cc/transcripts/770703dcvrn/">770703dcvrn</a>, and <a href="https://vedabase.cc/transcripts/770705dcvrn/">770705dcvrn</a>. Typeset in EB Garamond.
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
    bad_glyphs = [g for g in ("✦", "♦") if g in cleaned]
    print(f"MISSING_GLYPH_HITS: {bad_glyphs}")

    banned = [
        "delve", "tapestry", "a testament to", "navigate the landscape",
        "the realm of", "journey", "unlock", "unleash", "harness", "elevate",
        "leverage", "robust", "seamless", "cutting-edge", "game-changer",
        "synergy", "foster", "cultivate", "resonate", "underscore", "myriad",
        "plethora", "a host of", "crucial", "vital", "essential", "moreover",
        "furthermore", "it's not just", "whether you're", "fast-paced world",
        "at the end of the day", "the bottom line", "worth noting",
        "important to note", "dive in", "embark on",
    ]
    low = cleaned.lower()
    banned_hits = [w for w in banned if re.search(rf"\b{re.escape(w)}\b", low)]
    print(f"BANNED_WORDS_HITS: {banned_hits}")

    bad_domain = "vedabase.io" in html.lower()
    print(f"VEDABASE_IO_HIT: {bad_domain}")

    es_markers = ["En una frase:", "Diagrama ", "Preguntas y respuestas", "significado"]
    es_hits = [m for m in es_markers if m in cleaned]
    print(f"SPANISH_LEFTOVERS: {es_hits}")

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
