from C5N import HiloNoticiasC5N
from Lanacion import HiloNoticiasLaNacion
from HiloNoticias import HiloNoticias

from sklearn.metrics.pairwise import cosine_similarity
from pysentimiento import create_analyzer #

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

#pip install beautifulsoup4
#pip install unidecode
#pip install nltk
#pip install scikit-learn
#pip install seaborn
#pip install pysentimiento

#inicializar un hilo de noticias
def inicializar_hilo_noticias(url, num_noticias, noticia_selector, 
                              base_url, titulo_selector, resumen_selector, cuerpo_selector):
    return HiloNoticias(
        url=url,
        num_noticias=num_noticias,
        noticia_selector=noticia_selector,
        base_url=base_url,
        titulo_selector=titulo_selector,
        resumen_selector=resumen_selector,
        cuerpo_selector=cuerpo_selector
    )

#obtener las noticias procesadas
def obtener_noticias_procesadas(hilos):
    noticias = [hilo.obtener_stemming() for hilo in hilos]
    return noticias

#calcular la matriz de similitud del coseno
def calcular_matriz_similitud_coseno(noticias):
    vocabulario = set()
    for noticia in noticias:
        for palabra, _ in noticia:
            vocabulario.add(palabra)
    vocabulario = list(vocabulario)
    vocabulario_idx = {palabra: idx for idx, palabra in enumerate(vocabulario)}

    num_noticias = len(noticias)
    num_palabras = len(vocabulario)
    matriz_frecuencias = np.zeros((num_noticias, num_palabras))

    for i, noticia in enumerate(noticias):
        for palabra, frecuencia in noticia:
            idx = vocabulario_idx[palabra]
            matriz_frecuencias[i, idx] = frecuencia

    cosine_sim_matrix = cosine_similarity(matriz_frecuencias)
    return cosine_sim_matrix

#analizar los sentimientos de las noticias
def analizar_sentimientos(hilos):
    #
    analizador = create_analyzer(task="sentiment", lang="es")
    sentimientos = []
    for hilo in hilos:
        polaridades = []
        for titular in hilo.obtener_titulares():
            resultado = analizador.predict(titular)
            polaridad = resultado.probas["POS"] - resultado.probas["NEG"]
            polaridades.append(polaridad)
        sentimientos.append(np.mean(polaridades))
    return sentimientos

#mostrar la matriz de similitud del coseno
def mostrar_matriz_similitud_coseno(matriz_similitud, nombres_medios):
    plt.figure(figsize=(10, 8))
    sns.heatmap(matriz_similitud, annot=True, fmt=".2f", cmap="coolwarm", cbar=True,
                xticklabels=nombres_medios, yticklabels=nombres_medios)
    plt.title("Matriz de Similitud del Coseno entre Noticias")
    plt.xlabel("Noticias")
    plt.ylabel("Noticias")
    plt.show()

#mostrar el análisis de sentimientos
def mostrar_analisis_sentimientos(sentimientos, nombres_medios):
    plt.figure(figsize=(10, 6))
    sns.barplot(x=nombres_medios, y=sentimientos, hue=nombres_medios, palette="coolwarm", legend=False) #
    plt.xticks(rotation=45)
    plt.title("Análisis de Sentimientos de Noticias por Medio")
    plt.xlabel("Medios")
    plt.ylabel("Polaridad del Sentimiento")
    plt.show()

#hilos de noticias


hilos = [
    inicializar_hilo_noticias('https://www.infobae.com/economia/', 5, 'div.default-chain-inner-ctn', 'https://www.infobae.com', 'h1', 'h2.article-subheadline', 'div.body-article'),
    inicializar_hilo_noticias('https://www.clarin.com/economia', 5, 'article.sc-2279dab7-0.ZSMLS', 'https://www.clarin.com', 'h1', 'h2.storySummary', 'div.StoryTextContainer'),
    inicializar_hilo_noticias('https://www.tiempoar.com.ar/economia/', 5, 'div.title', 'https://www.tiempoar.com.ar', 'h1', 'div.subtitle', 'div.art-column-w-lpadding.pl-lg-5'),
    inicializar_hilo_noticias('https://www.somosjujuy.com.ar/economia/', 5, 'article.noti-box', 'https://www.somosjujuy.com.ar', 'h1', 'h2.sufix-ficha', 'article.content'),
    inicializar_hilo_noticias('https://eltribunodejujuy.com/seccion/economia', 5, 'article.nota.nota--gral', 'https://eltribunodejujuy.com', 'h1', 'div.articulo__intro', 'div.articulo__cuerpo'),
    inicializar_hilo_noticias('https://www.ambito.com/economia', 5, 'h2.news-article__title', 'https://www.ambito.com', 'h1', 'h2', 'article.article-body'),
    inicializar_hilo_noticias('https://www.pagina12.com.ar/secciones/economia', 5, 'div.p12-article-card-full', 'https://www.pagina12.com.ar', 'h1', 'p.h2.p12Header', 'div.article-main-content.article-text'),
    inicializar_hilo_noticias('https://www.lagaceta.com.ar/economia', 5, 'div.text', 'https://www.lagaceta.com.ar', 'h1', 'h2', 'div.articleBody'),
    HiloNoticiasLaNacion('https://www.lanacion.com.ar/economia/', 5),
    HiloNoticiasC5N('https://www.c5n.com/economia', 5)
]

"""
hilos = [
    inicializar_hilo_noticias('https://www.infobae.com/economia/', 10, 'div.default-chain-inner-ctn', 'https://www.infobae.com', 'h1', 'h2.article-subheadline', 'div.body-article'),
    inicializar_hilo_noticias('https://www.clarin.com/economia', 10, 'article.sc-2279dab7-0.ZSMLS', 'https://www.clarin.com', 'h1', 'h2.storySummary', 'div.StoryTextContainer'),
    inicializar_hilo_noticias('https://www.tiempoar.com.ar/economia/', 10, 'div.title', 'https://www.tiempoar.com.ar', 'h1', 'div.subtitle', 'div.art-column-w-lpadding.pl-lg-5'),
    inicializar_hilo_noticias('https://www.somosjujuy.com.ar/economia/', 10, 'article.noti-box', 'https://www.somosjujuy.com.ar', 'h1', 'h2.sufix-ficha', 'article.content'),
    inicializar_hilo_noticias('https://eltribunodejujuy.com/seccion/economia', 10, 'article.nota.nota--gral', 'https://eltribunodejujuy.com', 'h1', 'div.articulo__intro', 'div.articulo__cuerpo'),
    inicializar_hilo_noticias('https://www.ambito.com/economia', 10, 'h2.news-article__title', 'https://www.ambito.com', 'h1', 'h2', 'article.article-body'),
    inicializar_hilo_noticias('https://www.pagina12.com.ar/secciones/economia', 10, 'div.p12-article-card-full', 'https://www.pagina12.com.ar', 'h1', 'p.h2.p12Header', 'div.article-main-content.article-text'),
    inicializar_hilo_noticias('https://www.lagaceta.com.ar/economia', 10, 'div.text', 'https://www.lagaceta.com.ar', 'h1', 'h2', 'div.articleBody'),
    HiloNoticiasLaNacion('https://www.lanacion.com.ar/economia/', 10),
    HiloNoticiasC5N('https://www.c5n.com/economia', 10)
]
"""
#iniciar los hilos
for hilo in hilos:
    hilo.start()

#esperar a que los hilos terminen
for hilo in hilos:
    hilo.join()
    
nombres_medios = ["Infobae","Clarin","Tiempo","SomosJujuy",
    "ElTribuno","Ambito","Pagina12","LaGaceta",
    "LaNacion","C5N"
]

#
medios_con_noticias = []
hilos_con_noticias = []
for hilo, nombre in zip(hilos, nombres_medios):
    if hilo.obtener_stemming():
        hilos_con_noticias.append(hilo)
        medios_con_noticias.append(nombre)
    else:
        print("se deja afuera del analisis a:", nombre)
hilos = hilos_con_noticias
nombres_medios = medios_con_noticias

#print(hilos[2].obtener_stemming())
#print(hilos[2].obtener_texto())
#print(hilos[8].obtener_texto())

#noticias procesadas
noticias_procesadas = obtener_noticias_procesadas(hilos)

#matriz de similitud del coseno
matriz_similitud_coseno = calcular_matriz_similitud_coseno(noticias_procesadas)

#analizar los sentimientos
sentimientos = analizar_sentimientos(hilos)

# Mostrar resultados
mostrar_matriz_similitud_coseno(matriz_similitud_coseno, nombres_medios)
mostrar_analisis_sentimientos(sentimientos, nombres_medios)
