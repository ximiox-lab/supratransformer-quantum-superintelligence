# SupraTransformer and Quantum Artificial Superintelligence

**Certified Representation Expansion, Non-Compensatory Verification, and Coherent Recovery Under a Common Witness**

# SupraTransformer y Superinteligencia Artificial Cuántica

**Expansión representacional certificada, verificación no compensatoria y recuperación coherente bajo un testigo común**

Cristóbal Adolfo Cortés-Monroy Vicencio · XIMIOX LAB · Málaga, España  
[ORCID 0009-0008-8003-1398](https://orcid.org/0009-0008-8003-1398) · 24 December 2026 / 24 de diciembre de 2026

| Language / Idioma | Paper / Artículo | Standalone source / Fuente autónomo |
| --- | --- | --- |
| English | [English edition](SupraTransformer_and_Quantum_Artificial_Superintelligence_2026_EN.pdf) | [LaTeX EN](SupraTransformer_and_Quantum_Artificial_Superintelligence_2026_EN.tex) |
| Español | [Edición española](SupraTransformer_y_Superinteligencia_Artificial_Cuantica_2026_ES.pdf) | [LaTeX ES](SupraTransformer_y_Superinteligencia_Artificial_Cuantica_2026_ES.tex) |

[Python](verify_supratransformer_quantum_superintelligence.py) · [Results / Resultados](verification.json) · [SHA-256](SHA256SUMS.txt) · [Citation / Cita](CITATION.cff) · [Zenodo](.zenodo.json)

## English

### The scientific question

When a reading merges states that require different answers, every decoder of the reading faces an accuracy ceiling. SupraTransformer locates conflicting pairs, searches the available probes, compiles a conservative extension and checks thirteen conditions before adoption. The quantum construction binds the new observation to reversible logical control and recovery on the specified error space. A two-bit example develops the joint witness from acquisition to the recovered logical state.

### Test D · A controlled comparison

We optimize all four projection matrices of one scaled dot-product attention head. The reference experiment uses 400 full-batch Adam updates, identical initial weights and 208 parameters in both access conditions. Each task uses its entire finite domain for fitting and evaluation. The measured quantity is exact realizability on that domain. Section 9 gives the inputs, the loss, the learned baseline, the matched-access control and the acceptance rules.

| Task | Ceiling with original reading | Fitted attention | Attention with selected bit | Compiled SupraTransformer | Changed protected outputs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Noncommuting composition | 6/8 | 6/8 (75%) | 8/8 (100%) | 8/8 (100%) | 0/16 |
| Fourth-order parity | 8/16 | 8/16 (50%) | 16/16 (100%) | 16/16 (100%) | 0/32 |

The matched-access result isolates the effect of acquiring the missing bit. The expansion procedure also selects that bit, compiles the new function, checks old functions by projection and serializes the approved state. Each task tests missing and denied authorization, an invalid trust root, a stale proposal, a removed minterm and damage to an earlier function. The replay covers all 24 targets and all 48 prior outputs. The experiment evaluates a single attention head and a finite synthesis procedure. Generalization to unseen inputs requires a separate sampling design.

### Reproduce the results

Use CPython 3.12.16 and the standard library from the unpacked directory. The programs generate all inputs locally. The first command checks the supplied files. The next two run the same suite in text and JSON modes.

```sh
sha256sum -c SHA256SUMS.txt
python3 verify_supratransformer_quantum_superintelligence.py
python3 verify_supratransformer_quantum_superintelligence.py -json > local-run.json
```

The alternative `--json` is equivalent. `ALL PASS` is the success line. Exit code 0 indicates success, 1 indicates a failed check, and 2 signals disabled assertions or an invalid command line. In the JSON object, `experimental_table` contains the two task rows. Under `cases`, entry D stores the domains, fitted matrices, loss traces, conflicting pairs, candidate, controls, gate decisions and serialized memory. SHA-256 binds the recorded execution to the exact program bytes.

### Mathematical and experimental scope

- The finite-model campaign covers 643,281 cases. The integrated quantum campaign records 382,616 exact checks. The interaction study records 6,373,376 phase evaluations. Table 4 identifies each campaign.
- Appendices A–C reproduce the five original listings. They include the 1,594,323 gate vectors, 50 rejected mutations, expansion from 20 monotone functions to 256 Boolean functions and 1,036 recovery checks across 259 channels. The spectral residual was `1.1102230246251565e-16`. The program reports the original strict tolerance `1e-12` and the observed upper bound `1.12e-16` separately.
- Appendix D supplies the controlled experiment. Its 13 gates refer to the finite contract described in Section 9. Robustness covers row reversal and duplication. Authorization concerns the local sandbox.

## Español

### Pregunta científica

Cuando una lectura reúne estados que exigen respuestas distintas, la exactitud de cualquier decodificador de esa lectura tiene un límite. SupraTransformer localiza los pares conflictivos, explora las sondas disponibles, compila una extensión conservadora y comprueba trece condiciones antes de adoptarla. La construcción cuántica vincula la nueva observación al control lógico reversible y la recuperación en el espacio de errores fijado. El ejemplo de dos bits desarrolla el testigo común desde la adquisición hasta el estado lógico recuperado.

### Prueba D · Comparación controlada

Optimizamos las cuatro matrices de proyección de una cabeza de atención por producto escalar escalado. El experimento utiliza 400 actualizaciones Adam sobre el lote completo, idénticos pesos iniciales y 208 parámetros en las dos condiciones de acceso. El ajuste y la evaluación emplean todo el dominio finito de cada tarea. Se mide la realizabilidad exacta en ese dominio. La sección 9 especifica entradas, pérdida, referencia ajustada, control a igual acceso y reglas de aceptación.

| Tarea | Techo con lectura inicial | Atención ajustada | Atención con el bit seleccionado | SupraTransformer compilado | Cambios protegidos |
| --- | ---: | ---: | ---: | ---: | ---: |
| Composición no conmutativa | 6/8 | 6/8 (75 %) | 8/8 (100 %) | 8/8 (100 %) | 0/16 |
| Paridad de cuarto orden | 8/16 | 8/16 (50 %) | 16/16 (100 %) | 16/16 (100 %) | 0/32 |

La comparación a igual acceso aísla el efecto de adquirir el bit perdido. El procedimiento de expansión también selecciona el bit, compila la nueva función, contrasta por proyección las funciones anteriores y serializa el estado aprobado. Cada tarea ensaya autorización pendiente y denegada, raíz de confianza incorrecta, propuesta caducada, eliminación de un minitérmino y alteración de una función previa. La reproducción abarca las 24 respuestas objetivo y las 48 salidas anteriores. El experimento evalúa una cabeza de atención y un procedimiento finito de síntesis. Generalizar a entradas inéditas requiere un diseño de muestreo propio.

### Reproducción

Ejecute desde el directorio descomprimido con CPython 3.12.16 y su biblioteca estándar. Los programas generan las entradas localmente. El primer comando comprueba los archivos y los dos siguientes ejecutan la misma batería en modo de texto y JSON.

```sh
sha256sum -c SHA256SUMS.txt
python3 verify_supratransformer_quantum_superintelligence.py
python3 verify_supratransformer_quantum_superintelligence.py -json > ejecucion-local.json
```

La opción `--json` es equivalente. La ejecución satisfactoria termina en `ALL PASS`. El código de salida 0 indica éxito, 1 señala un fallo y 2 indica aserciones desactivadas o argumentos incorrectos. En el informe JSON, `experimental_table` contiene las dos filas del ensayo. La entrada D de `cases` conserva dominios, matrices ajustadas, trayectorias de pérdida, pares conflictivos, propuesta, controles, puertas y memoria serializada. La huella SHA-256 vincula el informe a los bytes del programa.

### Alcance matemático y experimental

- La campaña del modelo finito comprende 643.281 casos. La integración cuántica registra 382.616 comprobaciones exactas. El estudio de interacciones comprende 6.373.376 evaluaciones de fase. La tabla 4 distingue las campañas.
- Los apéndices A–C reproducen los cinco listados originales. Incluyen 1.594.323 vectores de decisión, 50 mutaciones rechazadas, el paso de 20 funciones monótonas a 256 booleanas y 1.036 verificaciones de recuperación en 259 canales. El residuo espectral observado fue `1.1102230246251565e-16`. El programa separa la tolerancia estricta original `1e-12` de la cota observada `1.12e-16`.
- El apéndice D contiene la comparación controlada. Las trece puertas se aplican al contrato finito de la sección 9. La robustez cubre inversión y duplicación de filas. La autorización se limita al entorno local aislado.

## LaTeX · arXiv · Zenodo

Each source embeds its bibliography, monochrome vector diagrams, tables and code. To build a single language edition, select its corresponding `.tex` as the main document. The following commands build both with pdfLaTeX, Latin Modern and TikZ in a full TeX Live installation.

Cada fuente contiene bibliografía, diagramas vectoriales monocromáticos, tablas y código. Para compilar un solo idioma, seleccione el `.tex` correspondiente como documento principal. Estos comandos generan ambos con pdfLaTeX, Latin Modern y TikZ en una instalación completa de TeX Live.

```sh
mkdir -p build
for source in *_2026_EN.tex *_2026_ES.tex
do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build "$source"
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build "$source"
done
```

The Zenodo metadata identify both editions and link earlier research records. The citation below refers to this bilingual preprint.  
Los metadatos de Zenodo identifican las dos ediciones y vinculan registros anteriores. La cita corresponde a esta prepublicación bilingüe.

```bibtex
@misc{CortesMonroyVicencio2026SupraTransformer,
  author = {Cortés-Monroy Vicencio, Cristóbal Adolfo},
  title = {{SupraTransformer} and {Quantum Artificial Superintelligence}: Certified Representation Expansion, Non-Compensatory Verification, and Coherent Recovery Under a Common Witness},
  year = {2026},
  month = dec,
  howpublished = {XIMIOX LAB, Málaga, Spain},
  note = {Bilingual preprint, English and Spanish. ORCID 0009-0008-8003-1398}
}
```

[Creative Commons Attribution 4.0 International / Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/)
