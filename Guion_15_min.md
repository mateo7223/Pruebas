# Guion de demostración · 15:00

Antes de grabar, ejecuta el pipeline y activa el entorno. Abre VS Code, la presentación y el navegador. Los intervalos incluyen las acciones en pantalla. Ensaya con cronómetro y comprueba el audio.

## 00:00–00:30 · Objetivo

**¿Qué errores escapan a una suite con cobertura completa?**

`Portada y agenda`

Presenta tu nombre, la asignatura y la pregunta. Anticipa que vas a mostrar dos cambios del algoritmo que antes sobrevivían y cómo se corrigieron. Pasa por la agenda sin leerla.

## 00:30–01:30 · Arquitectura

**JavaScript ejecuta las pruebas de pedidos y búsqueda.**

`git log --oneline`

Abre la carpeta en VS Code. Ubica el primer commit con el material docente y los cambios por sección. Abre jasmine.json y enseña las dos suites. Sigue el recorrido desde los archivos Python hasta los resultados JSON y el panel HTML.

## 01:30–03:00 · Framework híbrido

**Tres pedidos comprueban el cálculo completo del importe.**

`npx jasmine p1s1_framework_hibrido.spec.js`

Abre p1s1 y señala la cadena de subtotal, impuesto y redondeo. Calcula tres unidades de 1,23 hasta llegar a 4,24. Ejecuta la suite. Muestra cómo el espía conserva argumentos y retornos. Enseña el generador de artículos con semilla 34 y el recuento de cien avisos.

## 03:00–04:30 · Búsqueda binaria

**Los 18 mutantes quedaron detectados.**

`npx jasmine p1s2_busqueda_avanzada.spec.js`

Abre vigilar en p1s2. Explica cómo el arreglo vacío revela una lectura fuera de rango. Muestra por qué probar primero la desigualdad hace observable el cambio a menor o igual. Usa el ejemplo [4] con objetivo 4. Ejecuta la suite y abre evidencias/3.txt. Distingue 17 fallos de prueba del bucle vacío que agotó el tiempo.

## 04:30–06:00 · Métricas

**Las once pruebas mantuvieron su resultado en cinco rondas.**

`node p1s3_metricas.js`

Abre metricas.json. Relaciona las nueve definiciones con once pruebas ejecutadas. Señala el bucle con complejidad dos y compara su duración con la del aviso. Explica por qué cinco rondas con datos fijos aún pueden ocultar intermitencias. Contrasta ramas y mutación.

## 06:00–08:00 · Combinatoria

**Las 26 consultas de AA2 volvieron a cubrir los 139 pares.**

`python p2s1_combinatoria.py`

Muestra casos_pairwise.csv y los cinco factores. Explica cómo se reducen 500 combinaciones a 26. Ejecuta el generador y señala el cotejo con las filas originales. En combinatoria.json distingue las 300 consultas de entrenamiento de las 26 de reserva. Compara los cuatro fallos originales con los cinco detectados en las diez primeras filas priorizadas. Localiza CP-16 en el puesto 12 y explica por qué ejecutarías todas las filas.

## 08:00–10:00 · Pipeline

**Las ocho etapas terminaron correctamente.**

`python p2s2_pipeline.py`

Inicia el comando al comenzar el bloque. Mientras corre, muestra ETAPAS y abre casos_sin_codigo.csv. Lee la fila del arreglo vacío y explica el índice esperado. Regresa a la terminal, comprueba los ocho estados y abre evidencias/1.txt. Verifica cero advertencias con el umbral original de cinco. Muestra qué archivo consume el dashboard y dónde se guarda el reporte de mutación.

## 10:00–11:30 · Comparación

**Las tres vías detectaron los mismos tres defectos de salida.**

`python p3s1_comparacion.py`

Presenta el CSV como alternativa docente a TestCraft. Abre ensayo.html y comparacion.json. Compara las diez entradas y explica la interacción de Selenium con el navegador. Lee el valor p actual, compáralo con 0,05 y aclara que los tiempos varían. Explica el ROI con 24 ciclos y distingue los costos simulados.

## 11:30–13:00 · Confiabilidad

**El modelo combinado perdió frente a la referencia simple.**

`python p3s2_modelo_confiabilidad.py`

Abre MODULOS y explica el origen simulado de las series. Traza la separación en la semana ocho. Compara la curva logarítmica con la que se aproxima a un límite. En modelo.json señala la esperanza de filtros, su probabilidad de cero fallos y los errores de ambas alternativas.

## 13:00–14:00 · Dashboard

**El panel reúne siete vistas y permite filtrar los casos.**

`Start-Process .\dashboard.html`

Abre Pipeline y revisa la etapa más lenta. Pasa a Mutación y muestra que no hay supervivientes. En Catálogo escribe Tecnología, revisa las prioridades y limpia el filtro. Abre Confiabilidad y localiza la columna R.

## 14:00–15:00 · Reflexión

**La cobertura de pares es verificable y la predicción sigue en evaluación.**

`Diapositivas 12 y 13`

Resume la decisión de ejecutar CSV y Jasmine con cada cambio. Explica cuándo repetirías la mutación y qué aporta WebDriver. Propón medir reparaciones y recoger fallos por transacción. Muestra las fuentes y cierra retomando la pregunta inicial sobre los dos mutantes.
