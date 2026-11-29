# CORREGIR

Formato: `- [ ] [Etiqueta] descripcion`

Etiquetas:

- Build: compilacion, labels y referencias cruzadas
- Rigor: errores factuales y numericos
- Estilo: preferencias de redaccion
- Terminologia: nombres consistentes
- Figuras: TikZ y contenido de cada figura
- Referencias: bibliografia
- Contenido: flujo y estructura de las secciones

- [x] [Build] Makefile usaba -bibtex: reemplazado por .latexmkrc con biber
- [x] [Build] Agregar csquotes
- [x] [Build] Label fig:transformer_completo duplicada en fig_positional_encoding, ahora fig:positional_encoding
- [x] [Build] Label tab:hiperparametros duplicada (05:194 y 06:138): renombrar a tab:hiperparametros_generales y tab:hiperparametros_minimo y actualizar los \ref
- [x] [Build] Referencias a sec:conclusiones y sec:implementacion comentadas hasta R3
- [ ] [Build] Paquetes sin uso aparente: algorithm, algpseudocode, listings
- [x] [Build] Portada sin universidad ni docente

- [x] [Rigor] Ejemplo de atencion (fig_atencion_ejemplo lineas 71-73 y 84-86, texto 04:124-129): A = [[0.40, 0.40, 0.20], [0.20, 0.40, 0.40], [0.25, 0.50, 0.25]] y Z = [[0.60, 0.40], [0.40, 0.60], [0.50, 0.50]]
- [x] [Rigor] Interpretacion del ejemplo: la fila de comio es (0.20, 0.40, 0.40), atiende a si mismo y a raton, poco a gato
- [x] [Rigor] Parametros del prototipo: 198,272 por bloque, total ~0.41M con 65 caracteres (06:194 y 06:207 dicen 200K)
- [x] [Rigor] 06:203 dice "exactamente la misma arquitectura que GPT-2": GPT-2 usa posiciones aprendidas, GELU y pre-LayerNorm
- [x] [Rigor] 05:37-41: la atencion sin posiciones es equivariante a permutaciones, no invariante
- [x] [Rigor] 05:102-105: las residuales no resuelven el gradiente desvanecido de las RNN
- [ ] [Rigor] 04:171-179: escribir la mascara como QK^T/sqrt(d_k) + M y explicar que -inf da peso 0
- [ ] [Rigor] Convencion de matrices inconsistente: q = W_Q x (04:62) contra Q W_Q (04:143) y x W_1 (05:90)
- [x] [Rigor] 06:164-166: la justificacion de h=4 con patrones foneticos y morfologicos es especulativa
- [x] [Rigor] 06:42-44: el mapeo de caracteres a indices no es aprendido
- [x] [Rigor] 06:61: dice "entrada al encoder" en un modelo decoder-only
- [ ] [Rigor] Abstract y 01:30-33 describen el prototipo como implementado
- [ ] [Rigor] Anexo: GPT-3 son 3640 petaflop-dias, unos 100 GPU-anios a 100 TFLOPS efectivos
- [x] [Rigor] Verificar con script el ejemplo de Hopfield de 4 neuronas y la matriz de codificacion posicional

- [x] [Estilo] Em dashes: 92 apariciones en sections/, figures/ y main.tex (02:30, 02:264, 03:60, 03:110-111, 03:119, 04:202-203, 05:177-179 y cabeceras de figuras)
- [ ] [Estilo] Revisar que no haya emojis

- [x] [Terminologia] Cap 6 y anexo: usar "bloque Transformer con mascara causal" en lugar de "bloque encoder" y explicarlo una vez en el cap 5
- [ ] [Terminologia] 04:167: la auto-atencion tambien es central en el decoder

- [x] [Figuras] Estilos reservados out y pos renombrados a outblk y posblk
- [x] [Figuras] fig_positional_encoding.tex es una copia de fig_transformer_completo.tex: falta crear la figura real de codificacion posicional (valores en verify/positional_encoding.py)
- [ ] [Figuras] fig_perceptron_ml no se incluye en ninguna seccion: usar o borrar
- [x] [Figuras] fig_ambiguedad: tokens superpuestos ("depositar" cortado, "del" tapado) y el globo de nota pisa el contexto B
- [x] [Figuras] fig_dependencias: "su" tapa a "presento", la leyenda choca con la nota, abreviaturas "cient." e "invest."
- [x] [Figuras] fig_dependencias y 03:82: la figura dice 8 tokens de distancia y el texto dice 6; hay 7 tokens entre cientifico y presento (distancia 8)
- [x] [Figuras] fig_ejemplo_contexto: rota (textos superpuestos en los tres pasos), rehacer con layout relativo
- [x] [Figuras] fig_ejemplo_contexto: usa "Vi a la estrella con el telescopio" mientras el cap usa "banco" y "espia"; unificar el ejemplo
- [x] [Figuras] fig_atencion_intuicion: sus pesos (gato 0.55, raton 0.25) contradicen los del ejemplo numerico (gato 0.20, raton 0.40) sobre la misma oracion
- [x] [Figuras] fig_atencion_intuicion: etiquetas de tokens pegadas a las barras
- [x] [Figuras] fig_qkv: la etiqueta "representacion contextualizada" pisa a z_i, la flecha de softmax a la suma es casi invisible, etiquetas W_Q, W_K, W_V diminutas
- [x] [Figuras] fig_atencion_ejemplo: "Paso 3" se superpone con el titulo de A, flecha suelta de Z = A.V, disposicion escalonada
- [x] [Figuras] fig_multihead: cajas de las cabezas superpuestas y con texto cortado (W_V), flechas de Z_1 y Z_4 salen de la caja Concat, texto de proyecciones sobre las flechas
- [x] [Figuras] fig_multihead: asigna a cada cabeza un tipo de relacion (sintactica, semantica, correferencia, posicion) que no esta demostrado
- [ ] [Figuras] Revisar visualmente cada figura de los caps 3 a 6 y el anexo, incluyendo si el contenido tiene sentido, es escueto o se puede simplificar
- [x] [Figuras] Rediseñar fig_atencion_ejemplo: coordenadas absolutas y flecha de softmax suelta
- [x] [Figuras] Repasar las figuras del cap 2
- [x] [Figuras] Colores sueltos (blue!12, red!10) a paleta por concepto
- [ ] [Figuras] Reconstruir la lista de glitches graficos

- [ ] [Referencias] Citar o quitar del .bib: dosovitskiy2021vit, khan2022survey, soydaner2022attention, devlin2019bert, radford2019gpt2
- [ ] [Referencias] Adam citado a Goodfellow (06:114): usar Kingma y Ba 2015
- [ ] [Referencias] Layer Norm citado a Goodfellow (05:109): usar Ba et al. 2016
- [x] [Referencias] 05:118 atribuye a Vaswani que los bloques tempranos capturan sintaxis
- [ ] [Referencias] 03:71 cita bengio2003 para dependencias de largo alcance
- [ ] [Referencias] Agregar Bahdanau et al. 2015
- [ ] [Referencias] Quitar russell2020ai del .bib si no se usa

- [ ] [Contenido] Ejemplos heterogeneos (banco, espia, estrella, gato y raton, Hopfield aparte): unificar con una frase ancla del corpus
- [ ] [Contenido] Falta explicar tokenizacion antes de hablar de tokens, vocabulario y embeddings
- [ ] [Contenido] Cap 4: falta el puente de Bahdanau, la atencion es anterior al Transformer
- [ ] [Contenido] Cap 4: la conexion con Hopfield (04:191-195) merece subseccion propia con ejemplo numerico
- [ ] [Contenido] Cap 3: la ambiguedad sintactica sigue usando el ejemplo del espia con el telescopio, la frase ancla no tiene una
- [x] [Rigor] 03:112: la cita a Goodfellow no respalda que un modelo invariante a permutaciones no pueda modelar lenguaje
- [ ] [Contenido] Cap 3: la seccion usa tokens sin definirlos, falta una referencia a la seccion de tokenizacion
- [ ] [Contenido] Cap 3: fusionar analisis integrado y requerimientos, y mejorar la analogia con Hopfield en correferencia (03:139-144)
- [x] [Contenido] Cap 5: indicar al comienzo que el prototipo recorre solo el camino decoder-only
- [ ] [Contenido] Nota breve sobre tokenizacion (BPE) y por que se usa nivel caracter
- [x] [Figuras] fig_encoder_block: la nota de FFN y la de atencion pisan el marcador xN y la barra lateral, "residual" flota sin flecha, las notas de Layer Norm tocan la caja, las flechas de suma se montan sobre las cajas
- [x] [Figuras] fig_transformer_completo: el titulo DECODER queda tapado por "probabilidades de salida", la etiqueta xN del decoder pisa una flecha residual, "K, V del encoder" flota sin flecha propia, las residuales cruzan las cajas
- [x] [Figuras] fig_variantes_transformer: las flechas se montan sobre los textos Encoder y Decoder, "salida" y "K,V" se superponen en Encoder-Decoder, la tabla desborda a la izquierda de los diagramas
- [x] [Figuras] fig_pipeline_minimo: la caja de Entrenamiento tapa la caja "?" y su flecha, el ejemplo "hola" no usa la frase ancla, dice Encoder en un modelo decoder-only
- [ ] [Figuras] Captions de figuras muestran la clave del cite en negrita al compilarlas solas: verificar que en el documento principal salga el numero
- [x] [Contenido] Cap 5: el pipeline, el bloque encoder y la arquitectura completa describen el camino encoder-decoder; indicar desde el inicio que el prototipo usa solo el bloque con mascara causal
- [ ] [Contenido] Cap 5: la figura de codificacion posicional y los ejemplos de los bloques no usan la frase ancla
- [x] [Rigor] 05:117-121: la especializacion por profundidad (sintaxis en bloques tempranos) no esta respaldada por Vaswani
- [ ] [Rigor] 06:25-30: el vocabulario con el Quijote es de unos 90 caracteres y el calculo de 0.41M usa 65 (Tiny Shakespeare): recalcular al fijar el corpus
- [x] [Rigor] 06:209-211: la cita de Vaswani no respalda la escala hasta 175B de GPT-3
- [ ] [Rigor] 06:172-173: T=64 no alcanza para la frase ancla completa (unos 100 caracteres): decidir si se acorta la frase o se sube T
- [x] [Contenido] Cap 6: usar la frase ancla como ejemplo de la entrada y del pipeline en lugar de "hola"
