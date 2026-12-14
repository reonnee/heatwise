from pathlib import Path
import json
from flask import Flask, render_template, jsonify, abort, send_file

ROOT = Path(__file__).resolve().parent

def create_app(data_dir=None):
    app = Flask(__name__)
    data = Path(data_dir) if data_dir else ROOT / 'data'

    @app.get('/')
    def index():
        return render_template('index.html')

    #@app.get('/prototype')
    #def prototype():
    #    path = data / 'prototype.html'
    #    if not path.is_file():
    #       abort(404)
    #    return send_file(path, mimetype='text/html')

    @app.get('/api/health')
    def health():
        required = ['metadata.json', 'city.json', 'profiles.json', 'scenarios.json', 'barangays.geojson']
        missing = [name for name in required if not (data / name).is_file()]
        return jsonify(ready=not missing, missing=missing), (503 if missing else 200)

    @app.get('/api/bootstrap')
    def bootstrap():
        filenames = {'meta':'metadata.json','city':'city.json','profiles':'profiles.json','scenarios':'scenarios.json','geography':'barangays.geojson'}
        if any(not (data / name).is_file() for name in filenames.values()):
            return jsonify(error='Data missing. Run the Colab export notebook and extract the data folder.'), 503
        return jsonify({key: json.loads((data / name).read_text(encoding='utf-8')) for key,name in filenames.items()})

    @app.get('/api/cells/<int:barangay_id>')
    def cells(barangay_id):
        path = data / 'cells' / f'{barangay_id}.geojson'
        if not path.is_file():
            abort(404)
        return send_file(path, mimetype='application/geo+json')

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
