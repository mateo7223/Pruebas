# Evaluación en contacto con el docente

Mateo Álvarez · UIDE · 1-SIN-6A · Miguel Angel Rosero Aguas

## Apertura rápida

En la carpeta local Evaluacion_Contacto_Final abre dashboard.html con doble clic. Para ver el proyecto en VS Code abre esta carpeta completa. El entorno local ya tiene las dependencias. Para comprobar la evidencia sin modificarla ejecuta en la terminal de esa carpeta

```powershell
.\.venv\Scripts\python.exe auditoria.py
npm.cmd test
```

La ejecución de referencia registró 11 pruebas y 55 resultados estables. Se separó el contrato en validación de entrada y salida y se inicializaron los estados de mutación. El proxy de pruebas comprueba límites y cantidad de lecturas. La búsqueda comprueba primero la desigualdad y después la igualdad del pivote. La suite detectó 17 variantes por fallos de prueba y la eliminación del cuerpo del bucle provocó un tiempo agotado. No se modificó la configuración de Stryker.

## Reproducir en Windows y Visual Studio Code

Extrae todo el ZIP en una ruta corta, por ejemplo C:\QA. Abre la carpeta que contiene package.json con Archivo > Abrir carpeta. Abre Terminal > Nueva terminal en PowerShell. Instala Node.js 22 o superior, Git y Python 3.12. Se probó con Node 26.14.0 y Python 3.12. La primera ejecución de Selenium puede descargar Chrome for Testing y ChromeDriver. Necesita Internet y acceso a la caché del usuario.

```powershell
git log --oneline
node --version
npm.cmd ci
$python = "$HOME\AppData\Local\Programs\Python\Python312\python.exe"
& $python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe p2s2_pipeline.py
.\.venv\Scripts\python.exe auditoria.py
.\.venv\Scripts\python.exe verificar.py
Start-Process .\dashboard.html
```

Si Python está en otra ubicación usa su ruta en $python. En esta máquina el alias python de Windows apuntaba a Microsoft Store. Para los comandos breves del guion usa la terminal con el intérprete del entorno seleccionado o ejecuta lo siguiente.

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

El primer commit contiene los recursos ya descomprimidos de Documents/proyecto. No se encontró el contenedor ZIP original. El cuaderno Colab conserva la secuencia y recibe el código actualizado. Solo se verificó el entorno Windows. La plantilla de Word está completa y tiene una copia con el nombre de entrega.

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

Se aplican las alternativas del documento Requisitos_y_Ejecucion. CSV sustituye a TestCraft. Los tres métodos comparten la función y los defectos de salida de defectos.js. Se cronometró una pasada por caso sin arranque. WebDriver incluye interacción con DOM. El ROI supone el mismo costo por minuto y no considera licencias. Para sustituir los supuestos mide creación y reparación mensual de cada vía, actualiza las tuplas de desarrollo y mantenimiento de p3s1 y repite. Sustituye MODULOS de p3s2 por doce conteos acumulados semanales, complejidad y uso medidos antes de cualquier decisión operativa. SciPy ajusta los modelos sin Frestimate ni SMERFS.

## Presentación y video

El PowerPoint contiene las 13 diapositivas con notas para exponer. Presentacion_Mateo_Alvarez.pdf permite ver las láminas sin PowerPoint. Guion_15_min.md y Guia_grabacion_15_min_Mateo.pdf siguen los mismos tiempos y comandos. En la terminal de PowerShell define $py antes de empezar.

```powershell
$py = ".\.venv\Scripts\python.exe"
```

El video requiere grabación personal y enlace. Revisa la explicación con tus palabras y actualiza el enlace en el apartado Demostración en video del informe antes de publicar en Canvas.
