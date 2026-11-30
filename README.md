# Tortilla de maíz: competencia en la cadena (Evidencia 1, Competencia Económica)

Notebook: `tortilla_competencia.ipynb`. Abre en Google Colab y ejecuta "Entorno de ejecución → Ejecutar todo". Los datos se cargan desde la carpeta `datos/` de este repositorio.

## Datos (`datos/`)
| Archivo | Fuente | Consulta |
|---|---|---|
| sniim_tortilla_diario.csv | SNIIM, Precios de Tortilla por Días del Año (convertido con `scripts/sniim_a_csv.py`) | 21-oct-2026 |
| maiz_blanco_mayoreo.csv | SNIIM, anuario de granos básicos: Iztapalapa (origen Sinaloa), Guadalajara (Jalisco), Estrella NL (Tamaulipas) | 21-oct-2026 |
| inpc_genericos.csv | INEGI, INPC base 2Q jul-2018 | 21-oct-2026 |
| denue_tortillerias_panaderias_cdmx_edomex.csv | INEGI, DENUE 11/2026, clases 311830, 311811, 311812, entidades 09 y 15 | 30-nov-2026 |
| anuncios_locales.csv | Base propia de anuncios gremiales en prensa (protocolo ciego a precios) | 29-nov-2026 |
| censos_economicos_2018_2023.csv | INEGI, Censos Económicos 2019 y 2024, SAIC | 30-nov-2026 |

## Figuras
`figuras/G1_costos.png`, `G2_entrada.png`, `G3_anuncios.png`, `G4_margenes.png`. **Figura principal para el policy brief: G2_entrada.png.**

## Código auxiliar
`scripts/sniim_a_csv.py` convierte el texto copiado de la consulta del SNIIM a `sniim_tortilla_diario.csv`.
