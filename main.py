from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import os
import json
from datetime import datetime

app = Flask(__name__, static_folder='static')
CORS(app)

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    response = send_from_directory(app.static_folder, filename)
    # Evitar caché para archivos JSON
    if filename.endswith('.json'):
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'
    return response

@app.route('/api/health')
def health():
    return jsonify({"status": "ok", "message": "Dashboard de Ventas Mejorado - División de Vinos Levante"})

@app.route('/api/save-data', methods=['POST'])
def save_data():
    try:
        data = request.get_json()
        
        if not data or 'data' not in data:
            return jsonify({"success": False, "message": "No se recibieron datos"}), 400
        
        # Crear backup del archivo actual
        json_path = os.path.join(app.static_folder, 'dashboard_data.json')
        if os.path.exists(json_path):
            backup_path = os.path.join(app.static_folder, 'dashboard_data.json.backup')
            with open(json_path, 'r', encoding='utf-8') as f:
                backup_data = f.read()
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(backup_data)
        
        # Guardar nuevos datos
        new_data = {
            "data": data['data'],
            "fecha_actualizacion": data.get('fecha_actualizacion', datetime.now().strftime('%d/%m/%Y'))
        }
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(new_data, f, ensure_ascii=False, indent=2)
        
        # Log de actualización
        with open('/tmp/dashboard_autostart.log', 'a') as log:
            log.write(f"[{datetime.now()}] Datos actualizados: {len(data['data'])} registros, fecha: {new_data['fecha_actualizacion']}\n")
        
        return jsonify({
            "success": True,
            "message": "Datos guardados permanentemente",
            "records": len(data['data']),
            "fecha": new_data['fecha_actualizacion']
        })
        
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
