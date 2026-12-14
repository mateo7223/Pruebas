# Guion de video · 15 minutos

Abre la carpeta Evaluacion_Contacto_Final en VS Code. En PowerShell ejecuta una vez `$py = ".\.venv\Scripts\python.exe"`. Conserva la terminal abierta. Las frases entre comillas son sugerencias. Los tiempos incluyen la demostración.

## 1    00:00–00:20    Portada

«Buenas tardes. Soy Mateo Álvarez. Cuando probé la búsqueda de mi catálogo, recorrí todas las ramas del código. Aun así, dos cambios pasaron inadvertidos. Voy a mostrarles qué tuve que cambiar en las pruebas para darme cuenta.»

## 2    00:20–00:30    Las preguntas que guiaron mi trabajo

«Además de revisar la búsqueda, quise saber qué consultas probar primero y si podía anticipar las fallas de la tienda.»

## 3    00:30–01:30    Cómo organicé las pruebas

Cambia a VS Code. Señala las pruebas de Jasmine y los programas de Python. Muestra los últimos commits y abre jasmine.json. Reserva unos 15 segundos para señalar las dos suites.

`git log --oneline -6`

«Aquí se ven los cambios que fui haciendo. Del primer trabajo autónomo retomé la búsqueda binaria y del segundo, las 26 consultas del catálogo. Abrí jasmine.json para mostrarles las dos suites que se ejecutan. Con Python organicé las pruebas y el análisis. Al final, los resultados quedan en archivos JSON y puedo consultarlos juntos en el navegador.»

## 4    01:30–03:00    Del carrito al aviso de pago

Abre p1s1_framework_hibrido.spec.js. Muestra procesarPedido, espia e integracionAutomatica. A las 02:15 ejecuta la suite en la terminal.

`npx.cmd jasmine p1s1_framework_hibrido.spec.js`

«Imaginen que compro tres artículos de 1,23. Espero un subtotal de 3,69 y, con el 15 % de impuesto, un total de 4,24. Ese es uno de los pedidos que usé para comprobar el cálculo. Después verifiqué qué aviso recibiría el cliente. Para evitar envíos reales usé un espía que registra cada llamada.»

Señala el resultado de seis pruebas y cero fallos. Vuelve al código y busca el texto “conserva y propaga”.

«Con la semilla 34 genero cien artículos reproducibles. Compruebo que solo haya un aviso por pedido. También provoco un error de envío y verifico que el espía registre y propague la misma excepción.»

## 5    03:00–04:30    Dos cambios que pasaron inadvertidos

03:00–03:30. Abre p1s2_busqueda_avanzada.spec.js. Señala busquedaBinaria, validarEntrada y validarSalida. Ejecuta la suite y muestra las cinco pruebas.

`npx.cmd jasmine p1s2_busqueda_avanzada.spec.js`

«Si busco el número cuatro en una lista que solo contiene un cuatro, ¿qué debería recibir? El índice cero. En una lista vacía espero menos uno. Además de estos ejemplos, generé 500 entradas por propiedad con fast-check. Verifiqué que la búsqueda coincidiera con una referencia lineal y que encontrara cualquier valor que acabara de insertar.»

03:30–04:00. Busca vigilar y enseña el ejemplo [4]. Señala que la comparación menor que se evalúa antes de la igualdad.

«Un cambio hacía que el algoritmo leyera fuera del arreglo. Lo detecté vigilando los índices con un Proxy. En el otro, cambiar menor por menor o igual daba el mismo resultado porque ya había descartado la igualdad. Al invertir el orden de las comparaciones, la variante incorrecta descarta el cuatro que estoy buscando.»

04:00–04:30. Abre evidencias/3.txt y baja al resumen con Ctrl + Fin. Señala killed, timeout y survived.

«Stryker detectó el 100 % de los cambios. Las pruebas detectaron 17 cambios y otro agotó el tiempo porque el bucle quedó vacío. No hubo supervivientes. El pipeline repetirá esta medición en vivo.»

## 6    04:30–06:00    ¿Se repiten los resultados?

Muestra p1s3_metricas.js y ejecuta el comando. Abre metricas.json. Busca inestable, tiempo_ms y cobertura_vs_defectos. A las 05:30 abre evidencias/1.txt y evidencias/2.txt.

`node p1s3_metricas.js`

«Ejecuté las once pruebas cinco veces. Las 55 ejecuciones pasaron. En el código se ven nueve definiciones porque una de ellas genera tres pedidos. Cambié el orden de ejecución para buscar dependencias. Si un fallo ocurre muy pocas veces, cinco rondas todavía pueden pasarlo por alto.»

«Separé las validaciones del contrato e inicialicé los contadores de mutación. ESLint mantiene el umbral de cinco y ya no emite advertencias. c8 registró el 100 % de sentencias y ramas en ambos archivos. La mutación aporta otra pregunta. ¿Detectaríamos un cambio incorrecto en el comportamiento?»

## 7    06:00–08:00    ¿Qué consultas ejecutaría primero?

06:00–06:35. Abre casos_pairwise.csv. Señala los encabezados y dos filas. Cambia a p2s1_combinatoria.py y muestra FACTORES y generar_pairwise.

«El catálogo tiene 500 combinaciones de categoría, precio, orden, disponibilidad y entrega. Recuperé las 26 consultas de mi segundo autónomo y comprobé que cubrieran los 139 pares de valores. La pregunta ahora era qué pasaría si solo tuviera tiempo de probar diez consultas.»

06:35–07:15. Ejecuta el generador. Muestra riesgo y priorizar. Abre combinatoria.json y señala ID, probabilidad, prioridad y fallo.

`& $py p2s1_combinatoria.py`

«Reservé las 26 consultas originales para evaluar el orden. Entrené una regresión logística con otras 300 consultas de laboratorio. Sembré dos errores, uno en el límite de precio a domicilio y otro en el stock de tecnología para retiro. La prioridad combina un 60 % de probabilidad estimada y un 40 % de riesgo.»

07:15–08:00. Ejecuta la auditoría y señala las dos líneas que comparan el orden. En combinatoria.json busca CP-16.

`& $py auditoria.py`

«En las diez primeras consultas, el orden original encontró cuatro casos fallidos y el nuevo encontró cinco de seis. El área bajo la curva fue 0,85. El caso CP-16 quedó en el puesto doce y reveló el segundo defecto. Por eso mantengo las 26 consultas aunque ejecute primero las de mayor prioridad.»

## 8    08:00–10:00    Las ocho etapas en una sola ejecución

Lanza el pipeline apenas muestres la lámina. Mientras avanza, abre p2s2_pipeline.py en ETAPAS y casos_sin_codigo.csv. Vuelve a la terminal cuando termine.

`& $py p2s2_pipeline.py`

«Voy a ejecutar todo desde la terminal. Mientras corre, aquí pueden ver cómo conecté las ocho etapas. El CSV me permite agregar una prueba sin tocar JavaScript. Por ejemplo, en la fila vacío dejé la lista en blanco. Si la búsqueda devuelve algo distinto de menos uno, el caso falla.»

09:15–10:00. Muestra los ocho OK en evidencias/etapas.json y señala la etapa más lenta.

«Cada etapa deja un registro. Si una falla, el proceso devuelve un código de error. El dashboard permite revisar los resultados sin abrir cada registro por separado.»

## 9    10:00–11:30    La misma búsqueda en tres entornos

10:00–10:30. Abre p3s1_comparacion.py, señala navegador y muestra ensayo.html en el editor. Estos comandos repiten la comparación y muestran su resultado.

`& $py p3s1_comparacion.py`
`Get-Content .\comparacion.json -TotalCount 40`

«Probé las mismas diez entradas desde un archivo CSV, con Jasmine y con Selenium. El CSV es la alternativa sin código que usé en lugar de TestCraft. Selenium tuvo que escribir en el navegador, pulsar un botón y leer la respuesta. Los tres métodos detectaron los mismos tres defectos que introduje.»

10:30–11:05. En comparacion.json muestra media_ms, varianza, rho y p. Lee el valor actual. Si p es menor que 0,05, usa la conclusión siguiente. Si es mayor o igual, indica que esta ejecución no permite rechazar la hipótesis nula.

«Como repetí los mismos casos, usé Friedman para comparar tiempos emparejados. La hipótesis nula plantea distribuciones iguales. En la medición del informe, p fue aproximadamente 0,000225, inferior a 0,05. Hay evidencia de diferencias de tiempo. La varianza mide dispersión y la correlación de Spearman relaciona duración con detección por fila.»

11:05–11:30. Señala roi_proyectado. Las láminas expresan el valor en porcentaje.

«Proyecté seis meses con cuatro ciclos mensuales y un minuto manual ahorrado por caso y ciclo. El desarrollo y mantenimiento son supuestos. Selenium incluye interacción con la interfaz, así que su duración por sí sola no determina qué herramienta elegir.»

## 10    11:30–13:00    ¿Qué tan útil fue el pronóstico?

Muestra MODULOS en p3s2_modelo_confiabilidad.py. Ejecuta el modelo y abre modelo.json. Señala la serie, R, MAE y MAE_base. A las 12:30 compara los errores.

`& $py p3s2_modelo_confiabilidad.py`

«Quise saber si podía anticipar una semana sin fallas. Como no tenía registros reales de la tienda, simulé doce semanas. Combiné una curva logarítmica con una exponencial y ajusté el resultado según el uso y la complejidad. Después comparé el error de ese modelo con el de pronosticar siempre una falla por semana.»

«Con las primeras ocho semanas ajusté el modelo y con las cuatro restantes medí su error. En filtros, el error medio fue 0,117 frente a cero con la regla simple. Esa regla también ganó en pedidos y búsqueda. Con estos datos todavía no usaría el modelo para tomar decisiones en la tienda.»

## 11    13:00–14:00    El caso que quedó en el puesto doce

13:00–13:15. Abre el HTML desde PowerShell. Si estaba abierto, actualiza con Ctrl + R para ver la última ejecución del pipeline. Maximiza la ventana.

`Start-Process .\dashboard.html`

«Voy a volver al caso que se me habría escapado si hubiera parado después de diez consultas. Primero, en la vista Pipeline se ve cuánto tardó cada etapa. En la ejecución del informe, la mutación fue la más lenta.»

13:15–13:30. Pulsa Mutación. Muestra las columnas Killed, Timeout y Survived. Si alguna está fuera de la vista, desplázate horizontalmente.

«Aquí separo los fallos de prueba de los tiempos agotados. El total de supervivientes indica cuántos cambios escaparon a la suite.»

13:30–13:50. Pulsa Catálogo, escribe Tecnología en Filtrar filas y localiza CP-16. Borra el filtro. A las 13:50 pasa a Confiabilidad y señala R.

«Aquí está CP-16. Pedí tecnología en stock para retirar y apareció un producto agotado. Esta consulta quedó en el puesto doce. En la última vista pueden ver el pronóstico y el error que medí con las semanas simuladas.»

## 12    14:00–14:45    Qué cambiaría en la próxima versión

Regresa a PowerPoint con Alt + Tab y avanza a la diapositiva 12. Mira al público o al micrófono. No hace falta ejecutar más comandos.

«Me quedo con dos decisiones. La primera es revisar lo que comprueba cada prueba aunque la cobertura sea completa. El ejemplo del cuatro me ayudó a entenderlo. La segunda es usar el orden de prioridad para encontrar errores antes y después completar las 26 consultas. Si me hubiera detenido en la décima, habría dejado pasar el error de stock. Antes de usar el pronóstico en una tienda real, recogería fallas por transacción y mediría cuánto cuesta mantener las pruebas.»

## 13    14:45–15:00    Fuentes que consulté

«Estas son las fuentes que consulté y los dos trabajos que retomé. Lo que más me sirvió fue revisar los casos que mis primeras pruebas dejaron pasar. Muchas gracias.»

Al terminar la frase, deja dos segundos de margen, detén la grabación y comprueba la duración en el editor. El objetivo de 15:00 incluye la demostración y los cambios de ventana.
