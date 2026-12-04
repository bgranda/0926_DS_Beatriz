cd "C:\Users\bgran\REPO_PRUEBA\0926_DS_Profe\0926_DS_Beatriz\5-Productivización\Proyecto Productivizacion\06 flask app"

pip install -r requirements.txt

python app.py

http://127.0.0.1:5000/health

Debe devolver:

{
  "status":"ok",
  "model_loaded":true
}

Inicializar Git

Desde la carpeta raíz:

git init

Añadir archivos:

git add .

Primer commit:

git commit -m "Initial Flask API"

Crear repositorio GitHub

Ejemplo:
breast-cancer-survival-api

Conectar GitHub

git remote add origin https://github.com/TU_USUARIO/breast-cancer-survival-api.git

