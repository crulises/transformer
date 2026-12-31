# REVISAR

Cosas que se aceptaron por ahora y se re-revisan todas juntas en una pasada final.

Formato: `- [ ] [Etiqueta] descripcion`

Etiquetas: Figuras, Rigor, Contenido, Estilo, Build

- [ ] [Figuras] fig_pipeline_minimo: reemplazar los indices ilustrativos por los del tokenizador real del Quijote
- [ ] [Rigor] fig_pipeline_minimo: el fragmento de 5 caracteres no ejercita el contexto T=64, revisar junto con la decision de T
- [ ] [Figuras] Verificar en el PDF completo que las citas de los pies de figura salgan como numero y no como clave
- [ ] [Figuras] Revision global de las figuras rehechas (caps 3 a 6): consistencia de colores, tamanos de fuente y espaciado
- [ ] [Figuras] Cap 2: reemplazar gato, perro, auto, tren en fig_proyeccion_embedding por ejemplos de la frase ancla (R2)
- [ ] [Figuras] fig_som_proceso: la etiqueta de la primera flecha queda cerca de la primera grilla

## Paleta

- [ ] [Paleta] Revisar en conjunto todas las figuras tras unificar los colores en tres tonos por concepto, porque los tonos intermedios cambiaron un poco

## Texto de los caps 5 y 6

- [ ] [Cap 6] T=64 contra la frase ancla de unos 100 caracteres: el texto dice que se procesa en ventanas, decidir si se acorta la frase o se sube T
- [ ] [Cap 6] El conteo de 0.41M usa 65 caracteres y el Quijote da unos 90: recalcular al fijar el corpus
- [ ] [Cap 5] Matrices: la atencion ya usa Q = X W_Q^T y la FFN escribe x como fila, con aclaracion en el texto. Revisar el cap 6
- [ ] [Referencias] Adam a Kingma y Ba, Layer Norm a Ba et al., y confirmar la entrada brown2020gpt3 agregada

## Figuras sin uso

- [ ] [Figuras] fig_embeddings, fig_modulos, fig_requisitos, fig_training_loop y fig_perceptron_ml no se incluyen en ningun capitulo: usar en el anexo (R3) o borrar

## Fuentes

- [ ] [Referencias] GPT-1 y GPT-2: sus PDF no se pudieron leer en linea, la figura de variantes cita GPT-3 como fuente de la familia GPT
- [ ] [Referencias] T5, BART, LLaMA y Llama 3 se citan como preprints de arXiv: decidir si se agrega la publicacion en revista o congreso
- [ ] [Referencias] La entrada de GPT-2 ya existente en el bib sigue sin verificar

- [ ] [Citas] 5.7: los vocabularios de 32000 (LLaMA) y 50257 (GPT-3) no figuran en los articulos citados. Influyen menos del 1% en el total, pero falta fuente.
