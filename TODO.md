# TODO

Formato: `- [ ] [Etiqueta] descripcion`

Etiquetas (cada una es un release que termina con PDF limpio y tag de git):

- R0: setup reproducible
- R1: compilacion limpia, figuras y rigor numerico
- R2: redaccion de los capitulos 3, 4 y 5
- R3: conclusiones, anexo y cierre del documento
- R4: implementacion del prototipo
- R5: material extra

- [x] [R0] Runtime: Docker Desktop
- [x] [R0] Dockerfile sobre ubuntu:24.04 con TeX Live minimo
- [x] [R0] .latexmkrc con biber
- [x] [R0] Makefile: docker-build, pdf, pdf-local, watch, clean, cleanall, check, figures
- [x] [R0] make check: falla ante errores, referencias o citas indefinidas y labels duplicadas
- [x] [R0] make figures: cada figura sola, PNG en build/figcheck/
- [x] [R0] README para macOS y contenedor
- [x] [R0] preamble.tex separado de main.tex y csquotes agregado
- [x] [R0] GitHub Actions: compila en el contenedor y publica el PDF como artifact
- [x] [R0] Probar el workflow en GitHub
- [ ] [R0] Tag r0

- [x] [R1] Scripts de verificacion en verify/ y make verify
- [x] [R1] Cero errores y warnings revisados uno por uno
- [x] [R1] Definir la frase ancla y el corpus del hilo conductor: Quijote, aprobado
- [x] [R1] Rehacer con la frase ancla las figuras de los caps 3 y 4: ya usaban la frase ancla, se corrigieron superposiciones y se pasaron a la paleta
- [x] [R1] Crear la figura real de codificacion posicional
- [x] [R1] Rehacer las figuras de los caps 5 y 6: encoder_block, transformer_completo, variantes_transformer, pipeline_minimo
- [x] [R1] Revisar visualmente cada figura compilada sola
- [x] [R1] Formalizar la paleta con \colorlet en el preambulo
- [x] [R1] Portada: universidad, docente y fecha fija Diciembre 2026
- [ ] [R1] Tag r1

- [x] [R2] Nueva seccion De texto a tokens entre el cap 2 y el cap 3: que es un token, niveles (palabra, subpalabra, caracter), construccion del vocabulario, ejemplo con la frase ancla
- [x] [R2] Ejemplo breve de BPE en la seccion de tokens y por que el prototipo usa caracteres
- [ ] [R2] Figura fig_hilo_conductor: la frase ancla recorriendo tokens, ids, embeddings, posicion, atencion, bloque y siguiente caracter
- [ ] [R2] Introduccion: mapa del recorrido con fig_hilo_conductor
- [ ] [R2] Cada capitulo abre indicando en que etapa del hilo conductor estamos
- [ ] [R2] Reemplazar los ejemplos sueltos (banco, espia, estrella, gato y raton) por la frase ancla o fragmentos de ella
- [ ] [R2] Cap 3: revisar y hacer mas ameno
- [ ] [R2] Cap 4: revisar y agregar puente de Bahdanau antes de Q, K, V
- [ ] [R2] Cap 4: explicar Q, K y V de forma amena con ejemplos sobre la frase ancla, antes de las ecuaciones
- [ ] [R2] Cap 4: figura de la mascara causal como matriz triangular sobre los scores del ejemplo
- [x] [R2] Cap 5: revisar y aclarar que el prototipo es decoder-only
- [ ] [R2] Cap 6: repaso y alineacion con resultados reales
- [ ] [R2] Cada concepto en dos capas: intuicion con figura y luego formalizacion
- [ ] [R2] Tag r2

- [ ] [R3] Escribir 07_conclusiones.tex
- [ ] [R3] Reescribir el anexo conceptual y reactivar su \input
- [ ] [R3] Reactivar las referencias comentadas a conclusiones y anexo en la introduccion y el cap 6
- [ ] [R3] Revisar abstract y referencias cruzadas
- [ ] [R3] Tag r3

- [ ] [R4] Reorganizar el monorepo en paper/ y code/
- [ ] [R4] Corpus: Don Quijote de la Mancha (dominio publico) sin cabecera ni licencia de Gutenberg
- [ ] [R4] Modulo de tokenizacion por caracteres con el vocabulario construido del corpus
- [ ] [R4] Un modulo por concepto: embeddings, positional encoding, atencion, bloque, modelo, entrenamiento, generacion
- [ ] [R4] Python con versiones fijadas y semilla fija en el contenedor
- [ ] [R4] Tests que reproducen los ejemplos numericos del paper
- [ ] [R4] Modulo de atencion con Q, K y V sobre la frase ancla: proyecciones, scores, softmax y mezcla paso a paso
- [ ] [R4] Grafico de la atencion de Q, K y V: mapa de calor de pesos y flujo por etapa, con los mismos valores de fig_qkv
- [ ] [R4] Scripts o notebooks paso a paso con graficos
- [ ] [R4] Figuras de resultados: curva de perdida, mapa de atencion, proyeccion 2D de embeddings, texto generado por temperatura
- [ ] [R4] Anexo con parametros medidos y resultados reales
- [ ] [R4] Tag r4

- [ ] [R5] Elevar el documento a formato paper con teoria y practica implementada
- [ ] [R5] Guion de defensa en orden inverso: del texto generado hacia atras, explicando que parte hace posible cada otra
- [ ] [R5] Presentacion o guion de defensa
- [ ] [R5] Ejemplos corriendo del proyecto aparte de Uli

## Revision de figuras: comentarios del autor

- [x] [R2] Fig 1: explicar la codificacion posicional en palabras, aclarando que marca el orden y no mide similitud
- [x] [R2] Fig 1: explicar que es un bloque antes de usar el termino en el pipeline
- [x] [R2] Fig 1: explicar la capa Linear de salida, de 128 valores a una puntuacion por caracter
- [x] [R2] Fig 1: explicar softmax con formula y ejemplo numerico
- [x] [R2] Fig 2: aclarar que el bloque no fija la cantidad de tokens, eso lo da la longitud de contexto
- [x] [R2] Fig 2: agregar la evolucion de los modelos posteriores y sus longitudes de contexto, con fuentes
- [x] [R2] Fig 3: ampliar el concepto de representacion contextualizada con un ejemplo
- [x] [R2] Fig 3: indicar en el texto por que el prototipo no incluye encoder ni atencion cruzada
- [x] [R2] Fig 4: agregar divisiones verticales entre las tres variantes
- [x] [R2] Fig 4: citar las fuentes de BERT, T5, BART, GPT y LLaMA que respaldan su clasificacion
- [x] [R2] Fig 6: decir que funcion de perdida es y donde se define
- [x] [R2] Fig 6: relacionar la derivada parcial con el gradiente y la notacion nabla
- [x] [R2] Fig 6: explicar la notacion de asignacion con flecha a la izquierda
- [x] [R2] Fig 6: explicar por que se busca un minimo
- [x] [R2] Fig 8: definir la funcion sgn
- [x] [R2] Fig 9: explicar que cada circulo es una neurona, como se elige la BMU y que es cada termino de la ecuacion, con x como vector
- [x] [R2] Fig 10: explicar que la izquierda son los datos de entrada, como se arma y colorea el mapa, y la relacion con la grilla de la Fig 9
- [x] [R2] Fig 11: explicar como se aprende la matriz de embeddings
- [x] [R2] Fig 11: unificar la forma de E entre el cap 2 y el cap 6
- [x] [R2] Fig 15: decir en el pie que los pesos son ilustrativos y como se calculan
- [x] [R2] Fig 16: mostrar el paso de x a q, k y v con numeros
- [x] [R2] Fig 16: dar un nombre coloquial a z
- [x] [R2] Fig 17: decir que la Fig 16 es el mecanismo de una sola cabeza
- [x] [R2] Fig 17: explicar W^O y distinguirla de la W_o de salida del cap 6
- [ ] [R4] Fig 7: ejemplo practico que dibuje el paisaje de energia de Hopfield
- [ ] [R5] Fig 8: ejemplo de Hopfield con mas neuronas y patrones mas complejos
- [ ] [R5] Fig 3: evaluar una demo encoder-decoder con una tarea sintetica

## Lectura del documento: comentarios del autor, caps 2 y 3

- [x] [R2] 2.2 y 3.4: corregir que un MLP no es invariante a permutaciones, cada posicion tiene sus propios pesos
- [x] [R2] 2.3: explicar que es una unidad, los valores -1 y +1 y la simetria de los pesos, con un diagrama de conexiones
- [x] [R2] 2.3: presentar la actualizacion, la funcion signo, la energia y los minimos paso a paso, como en el MLP
- [x] [R2] 2.4: explicar que es la muestra x y sus caracteristicas, como se inicializan los pesos y que rol cumple la vecindad
- [x] [R2] 2.4: ilustrar w_i antes y despues de una actualizacion
- [x] [R2] 2.4: rehacer el ejemplo numerico con datos reconocibles y decir de donde salen la vecina y la lejana
- [ ] [R4] 2.4: ejemplo en codigo de un SOM con visualizacion
- [x] [R2] 2.5: aclarar que token no es lo mismo que palabra ni que su vector
- [x] [R2] 2.5: explicar el entrenamiento antes de decir que E se aprende, y que significa aprender en una tarea aparte o propia
- [ ] [R2] Todo el texto: reemplazar los punto y coma por comas o reescribir la frase, caps 1, 2, 3 y 5 listos
- [x] [R2] 2.6: ampliar las redes recurrentes con un grafico anotado que relacione cada parte de la ecuacion
- [x] [R2] 2.6: citar los dos problemas estructurales, verificando la fuente
- [x] [R2] 2.7: cabeceras de la tabla mas chicas y sin cortes de palabra
- [x] [R2] 2.5 y 3.1: definir token en un solo lugar, con las formas de tokenizar, y referenciarlo desde el otro
- [x] [R2] 3.2: la punta de la flecha se superpone con los globos en la figura de ambiguedad
- [x] [R2] 3.2: citar cada tipo de ambiguedad
- [x] [R2] 3.4: citar el comportamiento de MLP y RNN frente al orden

## Lectura del documento: cap 4, primeras notas

- [ ] [R2] 4.2: decir cuando se aprenden las matrices W_Q, W_K y W_V
- [ ] [R2] 4.2 y 4.3: explicar las dimensiones y por que d_k y d_v se nombran por separado, con notas al pie de algebra lineal
- [ ] [R2] 4.3: explicar cada termino de la ecuacion de softmax
- [ ] [R2] 4.4: desarrollar el ejemplo paso a paso, del que depende 4.5

## Lectura del documento: cap 4, segundas notas

- [ ] [R2] 4.5: explicar con intuicion por que cada cabeza trabaja en una dimension menor, con cita
- [ ] [R2] 4.5: decir como se obtienen las W_Q, W_K y W_V de cada cabeza
- [ ] [R2] 4.5: mostrar que operacion hace W^O, con numeros
- [ ] [R2] 4.5: distinguir la salida de W^O de la capa W_sal del final
- [ ] [R2] Definir d_model, d_k, d_v y la notacion de subindices y superindices en su primera aparicion
- [ ] [R2] 4.6: explicar la ecuacion de atencion causal con la matriz M dibujada y un ejemplo
- [ ] [R4] 4.6: demo de la mascara causal
- [ ] [R2] 4.7: explicar por que las matrices se llaman proyecciones en la primera mencion

## Lectura del documento: cap 5

- [x] [R2] 5.1: referenciar la seccion de embeddings donde se explica como se obtiene la capa
- [x] [R2] 5.1: referenciar la 5.2 y la 5.3 al mencionar posicion y bloques
- [x] [R2] 5.1: explicar de forma intuitiva la autoatencion enmascarada y la atencion cruzada
- [x] [R2] 5.1: definir proyeccion antes de usar el termino
- [x] [R2] Bloque: grafico y explicacion de que entra, que sale y con que objetivo en cada etapa
- [x] [R2] Bloque: aclarar que un bloque contiene las cabezas, es un nivel superior de anidamiento
- [x] [R2] Bloque: dar intuicion de la mascara con un ejemplo
- [x] [R2] 5.2: mostrar paso a paso como se calculan PE_0 y PE_1 y que papel tienen seno y coseno
- [x] [R2] 5.2: ilustrar frecuencias altas y bajas con los tokens del hilo conductor
- [x] [R2] 5.2: aclarar la figura de codificacion posicional
- [x] [R2] 5.3: decir que son los vectores que entran y salen de un bloque
- [x] [R2] 5.3: relacionar la red feed-forward con el MLP y la no linealidad
- [x] [R2] 5.3: ilustrar la ecuacion de la FFN y la idea de memoria de patrones
- [x] [R2] 5.3: explicar conexiones residuales y normalizacion de capa con ejemplos
- [x] [R2] 5.3: cambiar Supongase por Si se supone
- [x] [R2] 5.3: mostrar de donde salen los numeros del ejemplo de Mancha y vino, con su ecuacion
- [x] [R2] 5.4: ejemplos de la mascara y de la atencion cruzada
- [x] [R2] 5.7: relacionar las dimensiones del modelo con la cantidad de parametros publicada
- [x] [R2] 5.7: explicar por que el costo crece con n al cuadrado
- [ ] [R4] Demo: incluir la mascara y la representacion contextualizada con numeros reales del modelo
- [ ] [R2] 5.5: volver a revisar despues de las correcciones anteriores
