# Instrucciones ejecucion

Para ejecutarlo en local

cd "C:\Users\bgran\REPO_PRUEBA\0926_DS_Profe\0926_DS_Beatriz\5-Productivización\Proyecto Productivizacion\06 flask app"

pip install -r requirements.txt

python app.py

Probar el health check

http://127.0.0.1:5000/health

Probar la predicción

POST http://127.0.0.1:5000/predict

Body (JSON):

{
  "Age": 55,
  "T Stage": 2,
  "N Stage": 1,
  "6th Stage": 2,
  "Grade": 3,
  "A Stage": 1,
  "Tumor Size": 30,
  "Estrogen Status": 1,
  "Progesterone Status": 1,
  "Regional Node Examined": 15,
  "Regional Node Positive": 3,
  "Race_Other": 0,
  "Race_White": 1,
  "Marital Status_Married": 1,
  "Marital Status_Separated": 0,
  "Marital Status_Single": 0,
  "Marital Status_Widowed": 0
}