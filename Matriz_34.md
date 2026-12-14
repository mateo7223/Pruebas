# Revisión de la evaluación antes de grabar

Los valores de la segunda columna son los máximos de la rúbrica. La revisión distingue lo que se ejecutó de lo que falta demostrar. La nota le corresponde al docente.

| Criterio | Máximo | Evaluación y evidencia | Qué mostrar o reforzar |
|---|---:|---|---|
| Framework híbrido | 3 | Sólido. Seis pruebas de pedidos, cadenas automáticas, espía con excepciones y datos por tipo. | Enseñar cómo tres artículos de 1,23 terminan en 4,24. Como mejora, contrastar también los cien importes generados con un cálculo independiente. |
| Búsqueda binaria | 3 | Sólido. Dos propiedades de 500 ejemplos, contrato y 18 mutantes. Hay 17 detecciones directas y un tiempo agotado. | Mostrar el caso [4], el arreglo vacío y el resumen de evidencias/3.txt. |
| Métricas | 3 | Las cuatro métricas están implementadas. Las 55 ejecuciones pasaron. Solo se muta la búsqueda y se cuentan decisiones por definición de prueba. | Explicar por qué las tres cadenas comparten definición. No inferir una correlación entre módulos ni ausencia definitiva de intermitencia. |
| Orquestación | 5 | Funciona en laboratorio. AllPairsPy regenera las 26 consultas de AA2. Se verifican 139 pares. El modelo aprende con 300 casos separados y obtiene AUC de 0,85. | Contrastar cuatro frente a cinco casos fallidos entre los diez primeros. CP-16 queda en el puesto doce. Para demostrar aprendizaje continuo, conservar ejecuciones de varias versiones y evaluar con una posterior. |
| Pipeline | 5 | Ocho etapas verificadas, registros, salida de error y panel interactivo sin servidor. | Ejecutar en directo. Ordenar la duración por columna y mostrar el caso vacío del CSV. |
| Comparación | 4 | Parcial. Diez casos emparejados, Friedman, varianza y Spearman. El tiempo de ejecución se midió una vez por caso. Desarrollo y mantenimiento son supuestos. | Cronometrar la creación y la adaptación de los mismos casos en las tres vías. Registrar por separado los minutos humanos y los milisegundos de ejecución. Recalcular el retorno a seis meses con esas mediciones. |
| Modelo predictivo | 5 | Parcial. Ajuste logarítmico y exponencial por módulo con doce semanas simuladas. La regla de una falla semanal obtuvo menor error en los tres módulos. | Sustituir las series y pesos supuestos por registros de fallas, uso y complejidad observados si existen. Validar con semanas posteriores. Mantener explícito el alcance experimental si faltan datos. |
| Informe y documentación | 2 | Doce páginas, diez de contenido. Contiene capturas, citas y referencias. El enlace está pendiente. | Revisar APA 7, especialmente cursivas, autoría y referencias web. Insertar el enlace en la página 11 y exportar de nuevo. |
| Video | 2 | Pendiente. Hay trece diapositivas, notas y guía de 15 minutos. | Grabar pantalla y voz, comprobar audio y acceso en incógnito. Pegar el enlace en el informe y en Canvas. |
| Reflexión y viabilidad | 2 | El informe examina los mutantes, la priorización y la validación frente a una referencia sencilla. | Justificar qué ejecutarías con cada cambio y por qué todavía no usarías el pronóstico para asignar recursos. |

## Límites del ensayo

La guía de ejecución admite CSV como alternativa a TestCraft y modelos propios en SciPy como alternativa a las herramientas comerciales o antiguas. El generador combina la biblioteca AllPairsPy de AA2 con código propio de verificación, priorización y aprendizaje. Los seis casos fallidos del catálogo proceden de dos errores introducidos deliberadamente. Los tres defectos de la comparación son variantes de la salida de búsqueda.

## Antes de entregar

1. Ensayar el video con el archivo Guia_grabacion_15_min_Mateo.pdf. Entre los minutos 13 y 14, ordenar la duración, revisar los cambios detectados, buscar CP-16 con Ctrl + F y pulsar Ctrl + Fin.
2. Distinguir las cifras del informe de las nuevas ejecuciones. Los tiempos y el valor p pueden cambiar. La evidencia del ZIP corresponde al informe.
3. Tras grabar, actualizar el enlace en el Word y el PDF. Enviar el informe final, el ZIP con .git y dashboard.html y el enlace de video. Las diapositivas son opcionales según la guía.
