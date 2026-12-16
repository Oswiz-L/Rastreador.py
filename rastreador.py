from flask import Flask, redirect, request
import csv
import os
from datetime import datetime
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1)  # ahora sí, después de crear app

URL_EXTERNA = "https://www.youtube.com/watch?v=eBCmDbVwnoQ&list=LL&index=1919"
ARCHIVO_EXCEL = "registro.csv"

def inicializar_archivo():
    if not os.path.exists(ARCHIVO_EXCEL):
        with open(ARCHIVO_EXCEL, mode='w', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(['Usuario/Nombre', 'Fecha y Hora', 'IP del Usuario', 'Navegador'])

@app.route('/')
def inicio():
    return "¡El servidor de rastreo está encendido y listo!"

@app.route('/ir/')
@app.route('/ir/<id_usuario>')
def rastrear_y_redirigir(id_usuario="Usuario_Desconocido"):
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = request.remote_addr  # ProxyFix ya lo ajusta con X-Forwarded-For
    navegador = request.headers.get('User-Agent', 'Desconocido')

    try:
        with open(ARCHIVO_EXCEL, mode='a', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow([id_usuario, fecha_hora, ip, navegador])
        print(f"⚠️ Clic registrado para: {id_usuario} a las {fecha_hora}")
    except PermissionError:
        print(f"❌ ¡ALERTA! Clic detectado de {id_usuario}, pero NO SE GUARDÓ porque tienes el archivo Excel abierto.")

    return redirect(URL_EXTERNA)

if __name__ == '__main__':
    inicializar_archivo()
    app.run(debug=False, port=5000)  # debug en False porque lo expones con ngrok