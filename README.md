# Pruebas de software en un catálogo de comercio electrónico

Mateo Álvarez · UIDE · Diseño de Pruebas, Control de Calidad y Mantenimiento · 1-SIN-6A

[Informe técnico](Alvarez_Mateo_Evaluacion_Contacto.pdf) · [Presentación](Presentacion_Mateo_Alvarez.pdf) · [Resultados de las pruebas](evidencias/)

El proyecto evalúa la búsqueda binaria, el cálculo de pedidos y los filtros de un catálogo. La suite de Jasmine se complementa con pruebas de propiedades, contratos y mutación. El catálogo sirve para comparar dos órdenes de ejecución de las mismas 26 consultas.

## Resultados de referencia

El archivo [dashboard.html](dashboard.html) se abre en el navegador después de descargar el repositorio. Las tablas se ordenan pulsando los encabezados. Los registros están en evidencias/. En la copia publicada se expresan las rutas locales de c8 y Stryker respecto a la raíz del proyecto. Las cifras y los estados se conservan.

La ejecución de referencia registró 11 pruebas y 55 resultados estables. Se separó el contrato en validación de entrada y salida y se inicializaron los estados de mutación. El proxy de pruebas comprueba límites y cantidad de lecturas. La búsqueda comprueba primero la desigualdad y después la igualdad del pivote. La suite detectó 17 variantes por fallos de prueba y la eliminación del cuerpo del bucle provocó un tiempo agotado. No se modificó la configuración de Stryker.

## Reproducir en Windows y Visual Studio Code

Clona el repositorio con Git o extrae el ZIP en una ruta corta. Abre la carpeta que contiene package.json con Archivo > Abrir carpeta. Abre Terminal > Nueva terminal en PowerShell. Instala Node.js 22 o superior, Git y Python 3.12. Se probó con Node 26.14.0 y Python 3.12. La primera ejecución de Selenium puede descargar Chrome for Testing y ChromeDriver. Necesita Internet y acceso a la caché del usuario.

```powershell
node --version
npm.cmd ci
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe p2s2_pipeline.py
.\.venv\Scripts\python.exe auditoria.py
.\.venv\Scripts\python.exe verificar.py
Start-Process .\dashboard.html
```

Si Windows no reconoce python, utiliza la ruta del ejecutable de Python 3.12. Para ejecutar las etapas por separado en PowerShell, añade primero el entorno virtual a la ruta de la sesión.

```powershell
$env:Path = "$PWD\.venv\Scripts;$env:Path"
npm.cmd test
npm.cmd run cobertura
npm.cmd run mutacion
node p1s3_metricas.js
python p2s1_combinatoria.py
node csv.js
node csv.js --jasmine
python p3s1_comparacion.py
python p3s2_modelo_confiabilidad.py
```

## Estructura y evidencia

El cuaderno Evaluacion_Contacto_Colab.ipynb contiene una versión para experimentar con los programas. La ejecución de referencia se realizó en Windows con Chrome y Selenium.

La ejecución actualiza los JSON, dashboard.html y los registros de evidencias. verificar.py vuelve a generar el panel con las salidas existentes, comprueba el orden ascendente y descendente de la duración y captura imágenes. Para consultar la ejecución entregada sin modificarla, abre el HTML directamente. El informe recoge esa ejecución. Los tiempos, semillas de orden y expiraciones pueden variar. El historial Git permite recuperar la referencia. Usa git show HEAD:evidencias/etapas.json.

| Registro | Comprobación |
|---|---|
| 1.txt | ESLint con umbral 5. Cero advertencias y cero errores. |
| 2.txt | Jasmine y c8 sobre los dos archivos completos, incluido código de prueba. |
| 3.txt | Mutación de la búsqueda. El puntaje incluye Timeout. |
| 4.txt | Catálogo y regresión logística. combinatoria.json conserva las 300 observaciones de laboratorio. |
| 5.txt | Filas CSV. Cada valor contiene milisegundos y banderas de detección de tres defectos. |
| 6.txt | CSV, Jasmine y Selenium sobre la misma búsqueda. |
| 7.txt | Modelos por módulo, validación y proyección. |
| 8.txt | Cinco procesos Jasmine separados y complejidad de definiciones it. |

En casos_sin_codigo.csv usa punto y coma, lista ascendente de enteros separados por espacios, objetivo e índice esperado. Asigna descripciones únicas. Para una lista vacía deja el segundo campo vacío. El ensayo de duplicados fija el índice de AA1. El contrato general acepta cualquier coincidencia.

Si falla una etapa, consulta su registro y repite el pipeline. Si Chrome no arranca comprueba conexión y ejecuta python p3s1_comparacion.py con el entorno activo y Chrome instalado. El código de salida del pipeline es 1 si una etapa falla. ESLint devuelve error ante cualquier aviso.

## Interpretación

AA1 aporta la búsqueda binaria. AA2 aporta casos_pairwise.csv y los cinco factores del catálogo electrónico. AllPairsPy 2.5.1 reproduce las 26 filas de AA2 y compara sus valores antes de ordenar. Las 500 consultas posibles contienen 139 pares. Se reservan las 26 consultas originales y se entrenan los coeficientes con otras 300, sin solapamiento.

El inventario sintético incluye artículos en el límite de precio y artículos agotados. Se simulan dos regresiones en filtros de domicilio y retiro. Las diez primeras consultas pasaron de cuatro a cinco casos fallidos después de priorizar. CP-16 quedó en la posición 12 y detectó el fallo en retiro. Usa Ctrl + F para buscar CP-16 en la página. El orden mejora la detección temprana en este ensayo y conviene ejecutar las 26 filas. La búsqueda, los filtros y los pedidos son módulos probados de manera independiente.

Se aplican las alternativas del documento Requisitos_y_Ejecucion. CSV sustituye a TestCraft. Los tres métodos comparten la función y los defectos de salida de defectos.js. Se cronometró una pasada por caso sin arranque. WebDriver incluye interacción con DOM. El ROI supone el mismo costo por minuto y no considera licencias. Los tiempos humanos de desarrollo y mantenimiento son supuestos del escenario. Las doce semanas de fallas, la complejidad y el uso de los módulos se simularon para comparar dos modelos de crecimiento con una referencia de una falla semanal. En esta prueba, la referencia obtuvo menor error en los tres módulos.
