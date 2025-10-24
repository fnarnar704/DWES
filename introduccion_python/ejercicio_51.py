# Ejercicio 51 Concurso de chirigotas

# En la ciudad de Cádiz, los carnavales son famosos por sus "chirigotas" y el concurso del COAC que se celebran en el Gran Teatro Falla de Cádiz, los grupos que participan se dividen en cuatro modalidades: chirigotas, comparsas, coros y cuartetos. Cada agrupación recibe puntuaciones en distintas fases del concurso: preliminares, cuartos, semifinal y final. En cada fase, cada agrupación es puntuada por un jurado compuesto por cuatro miembros, por lo que se dispone de 4 puntuaciones para cada fase.

# Tu tarea es escribir una función que acepte un diccionario con las modalidades de los grupos (chirigotas, comparsas, coros, cuartetos). Para cada modalidad, tendrás un diccionario con las agrupaciones de esa categoría, donde las claves serán los nombres de las agrupaciones y los valores serán diccionarios de fases (preliminares, cuartos, semifinal, final). En cada fase, las puntuaciones serán listas de 4 números (una por cada miembro del jurado).

# La función debe calcular la media de las puntuaciones de cada agrupación para cada fase (promediando las 4 puntuaciones de los miembros del jurado) y luego calcular la media general de todas las fases en las que participó la agrupación.

# Usa la función map para redondear las puntuaciones a dos decimales antes de calcular las medias, y devuelve un nuevo diccionario con las agrupaciones y sus medias de puntuación total.

# Documenta la función y permite agregar puntuaciones adicionales usando args para fases específicas.

# Requisitos:

#   Diccionarios
#   Listas
#   Funciones
#   Argumentos de longitud variable (args)
#   Función map
#   Documentación de la función

grupos = {
    "chirigotas": {
        "Los Yesterday": {
            "preliminares": [9.1, 9.3, 9.0, 9.2],
            "cuartos": [9.4, 9.2, 9.1, 9.3],
            "semifinal": [9.6, 9.5, 9.4, 9.5],
            "final": [9.7, 9.6, 9.8, 9.7]
        },
        "Er Chele Vara": {
            "preliminares": [8.5, 8.6, 8.7, 8.9],
            "cuartos": [8.9, 8.8, 8.6, 8.7]
        }
    },
    "comparsas": {
        "Los Ángeles Caídos": {
            "preliminares": [9.5, 9.6, 9.7, 9.8],
            "cuartos": [9.7, 9.6, 9.8, 9.9],
            "semifinal": [9.8, 9.9, 9.8, 9.9],
            "final": [9.9, 9.9, 9.8, 9.8]
        },
        "Los Millonarios": {
            "preliminares": [9.3, 9.4, 9.5, 9.6],
            "cuartos": [9.6, 9.5, 9.7, 9.8],
            "semifinal": [9.7, 9.6, 9.7, 9.8]
        }
    },
    "coros": {
        "La Trinidad": {
            "preliminares": [9.0, 9.1, 9.2, 9.3],
            "cuartos": [9.3, 9.4, 9.5, 9.6],
            "semifinal": [9.5, 9.6, 9.7, 9.8],
            "final": [9.7, 9.8, 9.9, 9.8]
        },
        "El Batallón Fletilla": {
            "preliminares": [8.8, 8.9, 9.0, 9.1],
            "cuartos": [9.0, 9.1, 9.2, 9.3],
            "semifinal": [9.2, 9.3, 9.4, 9.5]
        }
    },
    "cuartetos": {
        "Tres notas Musicales": {
            "preliminares": [9.2, 9.3, 9.1, 9.4],
            "cuartos": [9.4, 9.5, 9.3, 9.6],
            "semifinal": [9.5, 9.6, 9.7, 9.6],
            "final": [9.7, 9.8, 9.6, 9.7]
        },
        "Ser o no Ser": {
            "preliminares": [8.7, 8.8, 8.9, 8.6],
            "cuartos": [8.9, 9.0, 8.8, 8.9]
        }
    }
}

def calcula_media_puntaciones(grupos, **kwargs):
    
    resultado = {}

    ag_nombre = kwargs.get("ag", None)
    fase_nombre = kwargs.get("fase", None)
    puntuaciones_adicionales = kwargs.get("puntuaciones")

# Ejemplo de uso:
calcula_media_puntuaciones(grupos, ag="Los yesterday",  fase="final")
calcula_media_puntuaciones(grupos, ag="Los yesterday")
calcula_media_puntuaciones(grupos)