

## app.py
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import psycopg2, os, json
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)
DATABASE_URL = os.getenv('DATABASE_URL')
ADMIN_CODE = os.getenv('ADMIN_CODE','270')

def conn():
    return psycopg2.connect(DATABASE_URL)

@app.route('/')
def home(): return render_template('index.html')

@app.route('/admin')
def admin(): return render_template('admin.html')

@app.route('/api/login', methods=['POST'])
def login():
    code = request.json.get('code','')
    return jsonify({'ok': code == ADMIN_CODE})

@app.route('/api/save', methods=['POST'])
def save():
    d = request.json
    cn = conn(); cur = cn.cursor()
    cur.execute('''INSERT INTO personnel(nom,prenoms,poste,service,date_affectation,diplomes)
                   VALUES(%s,%s,%s,%s,%s,%s)''',
                (d['nom'], d['prenoms'], d['poste'], d.get('service',''), d['date_affectation'], json.dumps(d['diplomes'])))
    cn.commit(); cur.close(); cn.close()
    return jsonify({'ok':True})

@app.route('/api/records')
def records():
    cn=conn(); cur=cn.cursor()
    cur.execute('SELECT id,nom,prenoms,poste,service,date_affectation,diplomes,date_saisie FROM personnel ORDER BY id DESC')
    rows=cur.fetchall(); cur.close(); cn.close()
    out=[]
    for r in rows:
        out.append({'id':r[0],'nom':r[1],'prenoms':r[2],'poste':r[3],'service':r[4],'date_affectation':str(r[5]),'diplomes':json.loads(r[6]),'date_saisie':str(r[7])})
    return jsonify(out)

@app.route('/api/delete/<int:rid>', methods=['DELETE'])
def delete(rid):
    cn=conn(); cur=cn.cursor(); cur.execute('DELETE FROM personnel WHERE id=%s',(rid,)); cn.commit(); cur.close(); cn.close()
    return jsonify({'ok':True})

if __name__ == '__main__':
    app.run(debug=True)

