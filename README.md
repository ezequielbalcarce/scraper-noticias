# Scraper de noticias económicas

Programa en Python que recolecta noticias de la sección Economía de diarios argentinos, compara qué tan parecido es lo que publican y mide el tono de sus titulares.

Fue el trabajo final de la materia optativa **Recuperación Avanzada de la Información** (Ingeniería en Informática, UNJu, junio de 2024). En diciembre de 2026 lo actualicé: cambié el análisis de sentimientos por uno pensado para español y ajusté los diarios que habían cambiado su página.

## Qué hace

1. **Web scraping:** entra a la sección Economía de 10 diarios y baja 5 noticias de cada uno (título, resumen y cuerpo). Usa un hilo por diario para no esperar a que termine uno para empezar con el siguiente.
2. **Procesamiento del texto:** pasa a minúsculas, saca signos y tildes, elimina las palabras vacías (stopwords) y reduce cada palabra a su raíz (stemming).
3. **Similitud del coseno:** representa cada diario como un vector con sus 100 raíces más frecuentes y los compara entre sí (modelo vectorial).
4. **Análisis de sentimientos:** calcula la polaridad de cada titular con su resumen, de -1 (negativo) a 1 (positivo), y muestra el promedio por diario.

## Resultados

Ejecución del 29/12/2026, con 5 noticias por diario.

![Matriz de similitud del coseno](img/similitud.png)

![Análisis de sentimientos por medio](img/sentimientos.png)

## Tecnologías

Python, Requests, BeautifulSoup, NLTK, scikit-learn, pysentimiento, NumPy, Matplotlib y Seaborn.

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
python Main.py
```

La primera vez descarga el modelo de sentimientos, así que tarda un poco más.

## Archivos

| Archivo | Contenido |
|---|---|
| `Main.py` | Lista de diarios, similitud, sentimientos y gráficos |
| `HiloNoticias.py` | Hilo genérico: recibe los selectores CSS de cada diario |
| `Lanacion.py` | Hilo para La Nación (saltea las notas para suscriptores) |
| `C5N.py` | Hilo para C5N |

## Limitaciones

- Depende del HTML de cada diario: si cambia la página, hay que actualizar los selectores. El programa avisa cuando un diario no devuelve noticias y lo deja afuera del análisis.
- A diciembre de 2026 funcionan 7 de los 10 diarios: Ámbito y C5N rechazan las consultas automáticas (error 403) y Clarín cambió su HTML, así que falta actualizar sus selectores.
- De Página 12 solo se obtienen el título y el resumen, por lo que su similitud con el resto da más baja.
- El modelo de sentimientos fue entrenado con tweets y la muestra es chica: los valores muestran el tono de esos titulares, no la postura del diario.
