import threading
import requests
import re

from bs4 import BeautifulSoup
from unidecode import unidecode

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer
from collections import Counter

#limpiar y procesar el texto sin mayúsculas ni signos
def limpiar_texto(texto):
    texto = unidecode(texto).strip()
    texto = texto.lower()  # Convertir a minúsculas
    texto = re.sub(r'[^\w\s]', '', texto)  # Reemplazar signos de puntuación con un espacio
    texto = re.sub(r'\s+', ' ', texto).strip()  # Eliminar espacios extra
    return texto

#obtener detalles de una noticia específica
def obtener_detalles_noticia(url):
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        
        #titulo
        titulo_elem = soup.find('h1')
        titulo = limpiar_texto(titulo_elem.text) if titulo_elem else "" #
        
        #resumen
        resumen_elem = soup.find('h2')
        resumen = limpiar_texto(resumen_elem.text) if resumen_elem else "" #
        
        #
        titulo_original = titulo_elem.get_text(separator=" ", strip=True) if titulo_elem else ""
        resumen_original = resumen_elem.get_text(separator=" ", strip=True) if resumen_elem else ""
        titular = titulo_original + ". " + resumen_original

        #cuerpo 
        cuerpo_elems = soup.find_all('p', class_='com-paragraph')
        cuerpo = ""
        for elem in cuerpo_elems:
            cuerpo += limpiar_texto(elem.get_text(separator=" ", strip=True)) + " " #
        cuerpo = cuerpo.strip() #
        
        return {
            'titulo': titulo,
            'resumen': resumen,
            'cuerpo': cuerpo,
            'titular': titular #
        }
    else:
        print(f"error al obtener la pagina de la noticia: {response.status_code}")
        return None

class HiloNoticiasLaNacion(threading.Thread):
    def __init__(self, url, num_noticias):
        threading.Thread.__init__(self)
        self.url = url
        self.num_noticias = num_noticias
        self.textos = []
        self.stemming = []
        self.titulares = [] #

    def run(self):
        response = requests.get(self.url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            #econtrar las noticias
            noticias = soup.find_all('article')
            contador_noticias = 0
            for noticia in noticias:
                if contador_noticias >= self.num_noticias:
                    break
                #verificar si la noticia es exclusiva para suscriptores
                es_exclusiva = noticia.find('span',
                                     title="Este es un contenido cerrado a Suscriptores")
                if es_exclusiva:
                    continue
                #URL
                noticia_url_elem = noticia.find('a')
                noticia_url = noticia_url_elem['href'] if noticia_url_elem else None
                if noticia_url:
                    if not noticia_url.startswith("http"):
                        noticia_url = "https://www.lanacion.com.ar" + noticia_url
                    detalles = obtener_detalles_noticia(noticia_url)
                    
                    if detalles:
                        self.textos.append(detalles['titulo'])
                        self.textos.append(detalles['resumen'])
                        self.textos.append(detalles['cuerpo'])
                        self.titulares.append(detalles['titular']) #
                        contador_noticias += 1
                    else:
                        print("no se pudieron obtener los detalles de la noticia.")
                else:
                    print("no se encontro url de la noticia.")
        else:
            print("error al obtener la pagina:", response.status_code)

        #
        if not self.textos:
            print("no se encontraron noticias en:", self.url)

        #concatenar todos los textos
        self.textos = ' '.join(self.textos)

        #tokenizar el texto
        tokens = word_tokenize(self.textos)

        #filtrar stop-words
        stop_words = set(unidecode(word) for word in stopwords.words('spanish')) #
        tokens_filtrados = [word for word in tokens if word.isalnum() and word not in stop_words]

        #aplicar stemming
        stemmer = SnowballStemmer('spanish')
        tokens_stemmed = [stemmer.stem(word) for word in tokens_filtrados]

        #contar las palabras más frecuentes
        frecuencia_palabras = Counter(tokens_stemmed)
        self.stemming = frecuencia_palabras.most_common(100)

    def obtener_stemming(self):
        return self.stemming
    
    def obtener_texto(self):
        return self.textos

    #
    def obtener_titulares(self):
        return self.titulares
        


