# Cosmología del Śrīmad-Bhāgavatam

Guías ilustradas de cosmología védica basadas en el Quinto Canto del *Śrīmad-Bhāgavatam* (y citas complementarias de *BG 15.13*, *SB 3.13.34* y la conversación en Vṛndāvana del 5 de julio de 1977 en `vedabase.cc`).

## PDFs incluidos

- **Enciclopedia en español (24 págs., 170 × 240 mm, dos columnas):** [`El-Universo-del-Bhagavatam.pdf`](El-Universo-del-Bhagavatam.pdf)
- **Encyclopedia in English (24 pp., 170 × 240 mm, two columns):** [`The-Universe-of-Srimad-Bhagavatam.pdf`](The-Universe-of-Srimad-Bhagavatam.pdf)
- **Versión sencilla progresiva Q&A en español (19 págs., 20 preguntas, 160 × 230 mm, una columna):** [`Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf`](Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf)
- **Simple progressive Q&A in English (18 pp., 20 questions, 160 × 230 mm, one column):** [`Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf`](Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf)
- **Compendio de 26 argumentos terraplanistas en español (22 págs., 160 × 230 mm, una columna):** [`Argumentos-Terraplanistas-y-Cosmologia-Vedica.pdf`](Argumentos-Terraplanistas-y-Cosmologia-Vedica.pdf)
- **Flat-earth arguments compendium in English (21 pp., 26 entries, 160 × 230 mm, one column):** [`Flat-Earth-Arguments-and-Vedic-Cosmology.pdf`](Flat-Earth-Arguments-and-Vedic-Cosmology.pdf)

## Reconstrucción (WeasyPrint)

```bash
python3 build.py                   # El-Universo-del-Bhagavatam.pdf
python3 build_en.py                # The-Universe-of-Srimad-Bhagavatam.pdf
python3 build_qa_simple.py         # Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf
python3 build_qa_simple_en.py      # Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf
python3 build_terraplanismo_es.py  # Argumentos-Terraplanistas-y-Cosmologia-Vedica.pdf
python3 build_terraplanismo_en.py  # Flat-Earth-Arguments-and-Vedic-Cosmology.pdf
```

## Estructura

- `assets/` — 5 ilustraciones editoriales sin texto y tipografía `EBGaramond` (`assets/fonts/`).
- `diagrams/` — 10 diagramas vectoriales SVG en español (`fig1`–`fig10`).
- `diagrams_en/` — 10 diagramas vectoriales SVG en inglés (`fig1`–`fig10`).
- `PROGRESS.md` — estado actual y registro de verificación.

## Fuentes

Todas las citas escriturales proceden literalmente de las ediciones originales de Su Divina Gracia A. C. Bhaktivedanta Swami Prabhupāda publicadas en [vedabase.cc](https://vedabase.cc) (inglés) y [vedabase.cc/es](https://vedabase.cc/es/) (español), junto con la transcripción íntegra de la conversación del 5 de julio de 1977 en Vṛndāvana ([`770705dcvrn`](https://vedabase.cc/transcripts/770705dcvrn/)).

---

*Illustrated Vedic cosmology guides based on the Fifth Canto of Śrīmad-Bhāgavatam, built with WeasyPrint and EB Garamond.*
