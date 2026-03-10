import peticiones

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/example1.txt"

def procesar_archivo(url):
    # Solo leer y mostrar (sin guardar)
    response = requests.get(url)
    
    if response.status_code == 200:
        print(response.text)
        return response.text
    else:
        print(f"Error: {response.status_code}")
        return None

procesar_archivo(url)