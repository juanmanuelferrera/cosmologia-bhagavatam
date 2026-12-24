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

.qa-block li {{
  position: relative;
  margin-bottom: 1.1mm;
  font-size: 9.5pt;
  line-height: 1.38;
  text-align: left;
}}

.qa-block li::before {{
  content: "•";
  color: #A8823A;
  font-size: 8.5pt;
  position: absolute;
  left: -3.4mm;
  top: 0;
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
"""


def build_html() -> str:
    fig1 = load_svg("fig1_brahmanda_14_lokas.svg")
    fig2 = load_svg("fig2_tres_escalas.svg")
    fig4 = load_svg("fig4_himalayas_dos_escalas.svg")
    fig5 = load_svg("fig5_kala_cakra_marcos.svg")
    fig6 = load_svg("fig6_australia_akarsana.svg")
    fig7 = load_svg("fig7_torre_densidades.svg")
    fig8 = load_svg("fig8_prabhupada_acintya.svg")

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
  <p class="banner-subtitle">Twelve progressive questions with color diagrams</p>
  <p class="banner-intro">A direct, readable guide following the natural order in which questions arise: from the two Himalayas and the fourteen planes to rotation, the poles, gravity, density, and Śrīla Prabhupāda's documented position.</p>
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

<footer class="footer-note">
  <strong>Verified sources:</strong> all scriptural quotes reproduce verbatim the original English editions at <a href="https://vedabase.cc/">vedabase.cc</a> (<em>BG 15.13; SB 3.13.34; SB 5.4.9, 5.16.1, 5.16.4–5, 5.16.7, 5.16.9–10, 5.17.9, 5.19.16–21, 5.20.2, 5.20.35, 5.20.38, 5.21.4, 5.21.8–9, 5.21.12, 5.22.2, 5.23.2–3, 5.24.7, 5.25.1–2</em>) and the full transcript at <a href="https://vedabase.cc/transcripts/770705dcvrn/">vedabase.cc/transcripts/770705dcvrn/</a>. Typeset in EB Garamond.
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
