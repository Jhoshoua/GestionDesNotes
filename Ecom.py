from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

# Configurer la connexion
conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost,1434;"   
    "DATABASE=Cyber;"
    "UID=sa;"
    "PWD=Abdoulaiev98*;"
    "TrustServerCertificate=yes;"
    
)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/clients')
def clients():
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    
    # Récupérer tous les clients
    cursor.execute("SELECT * FROM Client")
    clients = cursor.fetchall()
    
    conn.close()
    
    return render_template('clients.html', clients=clients)

if __name__ == '__main__':
    app.run(debug=True)