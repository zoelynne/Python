import peticiones

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/example1.txt"

def download_normal(url, filename):
    response = requests.get(url)
    
    if response.status_code == 200:
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"Archivo {filename} descargado")
    else:
        print(f"Error: {response.status_code}")

download_normal(url, "example1.txt")
f=open("example1.txt", "r")
print(f.read())
f.close()