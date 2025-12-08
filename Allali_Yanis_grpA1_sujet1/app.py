from flask import Flask, render_template, request, redirect, g
import pymysql.cursors

app = Flask(__name__)


def get_db():
    if 'db' not in g:
        g.db = pymysql.connect(
            host="serveurmysql",
            user="yallali",
            password="secret",
            database="BDD_yallali_tp",
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
    return g.db


@app.teardown_appcontext
def teardown_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()


@app.route('/')
def show_layout():
    return render_template('layout.html')


# ------------------- DEPARTEMENT -------------------
@app.route('/departement-usine/show')
def show_departement():
    mycursor = get_db().cursor()
    sql = "SELECT * FROM departement_usine ORDER BY id_departement ASC"
    mycursor.execute(sql)
    departements = mycursor.fetchall()
    return render_template('departement_usine/show_departement.html', departements=departements)


@app.route('/departement-usine/add', methods=["GET"])
def add_departement():
    return render_template('departement_usine/add_departement.html')


@app.route('/departement-usine/add', methods=['POST'])
def valid_add_departement():
    nom = request.form.get('nom_departement')
    logo = request.form.get('logo')
    mycursor = get_db().cursor()
    sql = "INSERT INTO departement_usine (nom_departement, logo) VALUES (%s, %s)"
    mycursor.execute(sql, (nom, logo))
    get_db().commit()
    return redirect('/departement-usine/show')


@app.route('/departement-usine/edit', methods=["GET"])
def edit_departement():
    id_dep = request.args.get('id_departement')
    mycursor = get_db().cursor()
    sql = "SELECT * FROM departement_usine WHERE id_departement=%s"
    mycursor.execute(sql, (id_dep,))
    dep = mycursor.fetchone()
    return render_template('departement_usine/edit_departement.html', dep=dep)


@app.route('/departement-usine/edit', methods=["POST"])
def valid_edit_departement():
    id_dep = request.form.get('id_departement')
    nom = request.form.get('nom_departement')
    logo = request.form.get('logo')
    mycursor = get_db().cursor()
    sql = "UPDATE departement_usine SET nom_departement=%s, logo=%s WHERE id_departement=%s"
    mycursor.execute(sql, (nom, logo, id_dep))
    get_db().commit()
    return redirect('/departement-usine/show')


@app.route('/departement-usine/delete', methods=["GET"])
def delete_departement():
    id_dep = request.args.get('id_departement')
    mycursor = get_db().cursor()
    sql = "SELECT * FROM departement_usine WHERE id_departement=%s"
    mycursor.execute(sql, (id_dep,))
    dep = mycursor.fetchone()
    return render_template('departement_usine/delete_departement.html', dep=dep)


@app.route('/departement-usine/delete', methods=["POST"])
def valid_delete_departement():
    id_dep = request.form.get('id_departement')
    mycursor = get_db().cursor()
    sql = "DELETE FROM departement_usine WHERE id_departement=%s"
    mycursor.execute(sql, (id_dep,))
    get_db().commit()
    return redirect('/departement-usine/show')


# ------------------- EMPLOYE -------------------
@app.route('/employe/show')
def show_employe():
    mycursor = get_db().cursor()
    sql = '''
        SELECT e.id_employe, e.nom_employe, e.ville_dept, e.date_embauche, 
               e.indice, e.salaire, e.photo, e.departement_id,
               d.nom_departement
        FROM employe e
        JOIN departement_usine d ON e.departement_id = d.id_departement
        ORDER BY e.id_employe ASC
    '''
    mycursor.execute(sql)
    employes = mycursor.fetchall()
    return render_template('employe/show_employe.html', employes=employes)


@app.route('/employe/add', methods=["GET"])
def add_employe():
    mycursor = get_db().cursor()
    sql = "SELECT id_departement, nom_departement FROM departement_usine ORDER BY nom_departement"
    mycursor.execute(sql)
    departements = mycursor.fetchall()
    return render_template('employe/add_employe.html', departements=departements)


@app.route('/employe/add', methods=['POST'])
def valid_add_employe():
    nom = request.form.get('nom_employe')
    ville = request.form.get('ville_dept')
    date_emb = request.form.get('date_embauche')
    indice = request.form.get('indice')
    salaire = request.form.get('salaire')
    photo = request.form.get('photo')
    dept_id = request.form.get('departement_id')
    mycursor = get_db().cursor()
    sql = '''
        INSERT INTO employe (nom_employe, ville_dept, date_embauche, indice, salaire, photo, departement_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    '''
    mycursor.execute(sql, (nom, ville, date_emb, indice, salaire, photo, dept_id))
    get_db().commit()
    return redirect('/employe/show')


@app.route('/employe/edit', methods=["GET"])
def edit_employe():
    id_emp = request.args.get('id_employe')
    mycursor = get_db().cursor()
    sql_emp = "SELECT * FROM employe WHERE id_employe=%s"
    mycursor.execute(sql_emp, (id_emp,))
    emp = mycursor.fetchone()
    sql_dept = "SELECT id_departement, nom_departement FROM departement_usine ORDER BY nom_departement"
    mycursor.execute(sql_dept)
    departements = mycursor.fetchall()
    return render_template('employe/edit_employe.html', emp=emp, departements=departements)


@app.route('/employe/edit', methods=["POST"])
def valid_edit_employe():
    id_emp = request.form.get('id_employe')
    nom = request.form.get('nom_employe')
    ville = request.form.get('ville_dept')
    date_emb = request.form.get('date_embauche')
    indice = request.form.get('indice')
    salaire = request.form.get('salaire')
    photo = request.form.get('photo')
    dept_id = request.form.get('departement_id')
    mycursor = get_db().cursor()
    sql = '''
        UPDATE employe 
        SET nom_employe=%s, ville_dept=%s, date_embauche=%s, indice=%s, 
            salaire=%s, photo=%s, departement_id=%s
        WHERE id_employe=%s
    '''
    mycursor.execute(sql, (nom, ville, date_emb, indice, salaire, photo, dept_id, id_emp))
    get_db().commit()
    return redirect('/employe/show')


@app.route('/employe/delete', methods=["GET"])
def delete_employe():
    id_emp = request.args.get('id_employe')
    mycursor = get_db().cursor()
    sql = '''
        SELECT e.id_employe, e.nom_employe, e.ville_dept, e.date_embauche,
               e.indice, e.salaire, e.photo,
               d.nom_departement
        FROM employe e
        JOIN departement_usine d ON e.departement_id = d.id_departement
        WHERE e.id_employe=%s
    '''
    mycursor.execute(sql, (id_emp,))
    emp = mycursor.fetchone()
    return render_template('employe/delete_employe.html', emp=emp)


@app.route('/employe/delete', methods=["POST"])
def valid_delete_employe():
    id_emp = request.form.get('id_employe')
    mycursor = get_db().cursor()
    sql = "DELETE FROM employe WHERE id_employe=%s"
    mycursor.execute(sql, (id_emp,))
    get_db().commit()
    return redirect('/employe/show')


# ------------------- ETATS EMPLOYE -------------------
@app.route('/employe/etat', methods=['GET'])
def show_etat_employe():
    mycursor = get_db().cursor()

    sql_global = '''
        SELECT d.nom_departement, 
               COUNT(e.id_employe) AS nb_employes,
               ROUND(AVG(e.salaire), 2) AS salaire_moyen,
               SUM(e.salaire) AS masse_salariale
        FROM departement_usine d
        LEFT JOIN employe e ON d.id_departement = e.departement_id
        GROUP BY d.id_departement, d.nom_departement
        ORDER BY nb_employes DESC
    '''
    mycursor.execute(sql_global)
    stats_departements = mycursor.fetchall()

    return render_template('employe/etat_employe.html', stats_departements=stats_departements)


@app.route('/employe/etat', methods=['POST'])
def show_etat_employe_param():
    date_debut = request.form.get('date_debut')
    date_fin = request.form.get('date_fin')

    mycursor = get_db().cursor()

    sql_global = '''
        SELECT d.nom_departement, 
               COUNT(e.id_employe) AS nb_employes,
               ROUND(AVG(e.salaire), 2) AS salaire_moyen,
               SUM(e.salaire) AS masse_salariale
        FROM departement_usine d
        LEFT JOIN employe e ON d.id_departement = e.departement_id
        GROUP BY d.id_departement, d.nom_departement
        ORDER BY nb_employes DESC
    '''
    mycursor.execute(sql_global)
    stats_departements = mycursor.fetchall()

    sql_filtered = '''
        SELECT e.nom_employe, e.ville_dept, e.date_embauche, e.salaire,
               d.nom_departement,
               ROUND(DATEDIFF(CURDATE(), e.date_embauche) / 365.25, 1) AS anciennete_annees
        FROM employe e
        JOIN departement_usine d ON e.departement_id = d.id_departement
        WHERE e.date_embauche BETWEEN %s AND %s
        ORDER BY e.date_embauche DESC
    '''
    mycursor.execute(sql_filtered, (date_debut, date_fin))
    employes_periode = mycursor.fetchall()

    return render_template('employe/etat_employe.html',
                           stats_departements=stats_departements,
                           employes_periode=employes_periode,
                           date_debut=date_debut,
                           date_fin=date_fin)


if __name__ == '__main__':
    app.run(debug=True)