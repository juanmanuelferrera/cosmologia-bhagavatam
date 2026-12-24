# Cosmología del Śrīmad-Bhāgavatam

Estado: Completadas, verificadas visualmente y copiadas al Escritorio las cuatro ediciones (Enciclopedia española 24 págs., Enciclopedia inglesa 24 págs., Q&A sencilla española 11 págs. y Q&A sencilla inglesa 10 págs.).
Siguiente: A la espera de revisión del usuario o cualquier nuevo ajuste.

## Ediciones entregadas

- **Enciclopedia en español (2 columnas, estilo *El Mundo Védico*):** `/Users/jaganat/git_projects/cosmologia-bhagavatam/El-Universo-del-Bhagavatam.pdf` (copia en `/Users/jaganat/Desktop/El-Universo-del-Bhagavatam.pdf`) · **24 páginas**, `170 × 240 mm`, `4,343,462 bytes`, `build.py`, `diagrams/fig1`–`fig8`.
- **Enciclopedia en inglés (2 columnas, estilo *The Vedic World*):** `/Users/jaganat/git_projects/cosmologia-bhagavatam/The-Universe-of-Srimad-Bhagavatam.pdf` (copia en `/Users/jaganat/Desktop/The-Universe-of-Srimad-Bhagavatam.pdf`) · **24 páginas**, `170 × 240 mm`, `4,336,268 bytes`, `build_en.py`, `diagrams_en/fig1`–`fig8`.
- **Versión sencilla progresiva Q&A en español (1 columna, 12 preguntas + 7 diagramas a color):** `/Users/jaganat/git_projects/cosmologia-bhagavatam/Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf` (copia en `/Users/jaganat/Desktop/Cosmologia-Bhagavatam/Cosmologia-Bhagavatam-Preguntas-y-Respuestas.pdf`) · **11 páginas**, `160 × 230 mm`, `814,233 bytes`, `build_qa_simple.py`, `diagrams/` (`fig1, fig2, fig4, fig5, fig6, fig7, fig8`). Incluye en la pregunta 12 el bloque de cuatro partes sobre Śrīla Prabhupāda (proyección ilustrativa claramente etiquetada como no textual, principio central y razonamiento, las cuatro citas documentadas y nota de alcance y honestidad).
- **Simple progressive Q&A in English (1 column, 12 questions + 7 color diagrams):** `/Users/jaganat/git_projects/cosmologia-bhagavatam/Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf` (copy in `/Users/jaganat/Desktop/Cosmologia-Bhagavatam/Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf`) · **10 pages**, `160 × 230 mm`, `812,721 bytes`, `build_qa_simple_en.py`, `diagrams_en/` (`fig1, fig2, fig4, fig5, fig6, fig7, fig8`). Mirrors the Spanish Q&A edition with verbatim 1972 English quotes from `vedabase.cc` and the July 5, 1977 Vṛndāvana transcript (`770705dcvrn`).
- **Activos compartidos:** 5 ilustraciones editoriales (`assets/`), 6 fuentes `EBGaramond-*.otf` (`assets/fonts/`), 8 SVG en español (`diagrams/`) y 8 SVG en inglés (`diagrams_en/`).

## Verificación

- **Enciclopedia española (24 págs.):** `170 × 240 mm` (`481.89 x 680.315 pts`), `EM_DASHES_OUTSIDE_QUOTES: 0`, `MISSING_GLYPH_HITS: []`, `BANNED_CLICHE_HITS: []`, `ZERO_ENGLISH_LEFTOVERS`, índice resuelto (`4, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23`), Entrada 2 sin cita duplicada y con tipografía uniforme, Entrada 8 con `fig8_prabhupada_acintya.svg`, `ES_DESKTOP_OK` (`cmp -s`).
- **Enciclopedia inglesa (24 págs.):** `170 × 240 mm` (`481.89 x 680.315 pts`), `EM_DASHES_OUTSIDE_QUOTES: 0`, `MISSING_GLYPH_HITS: []`, `BANNED_WORDS_HITS: []`, índice resuelto (`4, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23`), revisión visual completa de las 24 páginas (`qa_en_vfinal/sheet1.jpg`, `sheet2.jpg`), `EN_DESKTOP_OK` (`cmp -s`).
- **Versión sencilla Q&A (11 págs.):** `160 × 230 mm` (`453.543 x 651.969 pts`), `EM_DASHES_OUTSIDE_QUOTES: 0`, `MISSING_GLYPH_HITS: []`, `BANNED_CLICHE_HITS: []`, `ZERO_ENGLISH_LEFTOVERS`, revisión visual completa de las 11 páginas (`qa_simple2/sheet_all.jpg`), `SIMPLE_DESKTOP_OK` (`cmp -s`).
- **Simple progressive Q&A in English (10 pp.):** `160 × 230 mm` (`453.543 x 651.969 pts`), `812,721 bytes`, EB Garamond embedded, `EM_DASHES_OUTSIDE_QUOTES: 0`, `MISSING_GLYPH_HITS: []`, `BANNED_WORDS_HITS: []` (word-boundary check; only `Vitala` existed as substring), `VEDABASE_IO_HIT: False`, `SPANISH_LEFTOVERS: []`, full visual inspection of pages 1–10 (all 7 English SVGs crisp, page 10 balanced with footer), `DESKTOP_COPY_OK` (`cmp -s`).

## Registro

- [x] Retoque de Entrada 2 (eliminada cita duplicada `SB 5.20.38` y restaurada tipografía uniforme) en `build.py`.
- [x] Nuevo diagrama `fig8_prabhupada_acintya.svg` creado en español (`diagrams/`) e inglés (`diagrams_en/`) e integrado en ambas enciclopedias y en la versión sencilla.
- [x] Edición inglesa (`build_en.py`) igualada al formato enciclopédico en dos columnas de 24 páginas.
- [x] Versión sencilla progresiva de 12 preguntas y respuestas (`build_qa_simple.py`) creada con el orden original de la conversación y el bloque completo de 4 partes sobre Śrīla Prabhupāda en la pregunta 12.
- [x] Las tres copias en `/Users/jaganat/Desktop/` verificadas byte a byte con `cmp -s`.
- [x] Edición sencilla progresiva Q&A en inglés (`build_qa_simple_en.py`, `diagrams_en/`, `Cosmology-of-Srimad-Bhagavatam-Questions-and-Answers.pdf`, 10 págs.) creada, verificada visualmente página por página y copiada a `/Users/jaganat/Desktop/Cosmologia-Bhagavatam/` con `cmp -s`.
