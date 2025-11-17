from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('proyectos_tareas.db') 
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    query = '''
    SELECT 
        p.nombrepy AS nombre_proyecto,
        t.nombre AS nombre_tarea,
        t.estado AS estado_tarea,
        t.descripcion AS descripcion_tarea,
        t.imagen AS imagen_tarea
    FROM 
        proyectos p
    INNER JOIN 
        tareas t ON p.id = t.proyecto_id
    '''
    
    rows = conn.execute(query).fetchall()
    conn.close()
    
    return render_template('index.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)
   