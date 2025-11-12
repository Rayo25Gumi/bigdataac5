
countryData = []

def buildCountryList():
    file = open('./world-data-2023-CLEAN.csv','r',encoding='utf-8')
    dataset = file.read()
    filas = dataset.split('\n')
    encabezado, *registros = filas
    columnas = encabezado.split(',')

    for registro in registros:
        infoPais = registro.split(',')
        pais = {}
        for columna,dato in zip(columnas,infoPais):
            pais[columna] = dato
        countryData.append(pais)
    countryData
    file.close()
    return countryData

buildCountryList()


def getCountryData(country):
    for pais in countryData:
        if country == pais["Country"]:
            # for clave, valor in pais.items():
            #     print(f"{clave}: {valor}")
            return pais




