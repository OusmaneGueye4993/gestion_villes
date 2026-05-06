from flask import Flask, render_template, request, jsonify
from conf import get_db_connection

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/test-db", methods=["GET"])
def test_db():
    conn = None
    try:
        conn = get_db_connection()
        return jsonify({"message": "Connexion MySQL réussie"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route("/api/lire/villes", methods=["GET"])
def get_villes():
    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM villes ORDER BY id DESC")
            villes = cursor.fetchall()
        return jsonify(villes)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route("/api/lire/ville/<int:id>", methods=["GET"])
def get_ville(id):
    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM villes WHERE id = %s", (id,))
            ville = cursor.fetchone()

        if not ville:
            return jsonify({"error": "Ville non trouvée"}), 404

        return jsonify(ville)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route("/api/ajouter/ville", methods=["POST"])
def add_ville():
    conn = None
    try:
        data = request.get_json() or {}

        nom_ville = data.get("nom_ville", "").strip()
        code_ville = data.get("code_ville", "").strip()
        region = data.get("region", "").strip()
        pays = data.get("pays", "").strip()
        statut = data.get("statut", "").strip()

        if not all([nom_ville, code_ville, region, pays, statut]):
            return jsonify({"error": "Tous les champs sont obligatoires"}), 400

        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO villes (nom_ville, code_ville, region, pays, statut)
                VALUES (%s, %s, %s, %s, %s)
            """, (nom_ville, code_ville, region, pays, statut))

        conn.commit()
        return jsonify({"message": "Ville ajoutée avec succès"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route("/api/modifier/ville/<int:id>", methods=["PUT"])
def update_ville(id):
    conn = None
    try:
        data = request.get_json() or {}

        nom_ville = data.get("nom_ville", "").strip()
        code_ville = data.get("code_ville", "").strip()
        region = data.get("region", "").strip()
        pays = data.get("pays", "").strip()
        statut = data.get("statut", "").strip()

        if not all([nom_ville, code_ville, region, pays, statut]):
            return jsonify({"error": "Tous les champs sont obligatoires"}), 400

        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id FROM villes WHERE id = %s", (id,))
            ville = cursor.fetchone()

            if not ville:
                return jsonify({"error": "Ville non trouvée"}), 404

            cursor.execute("""
                UPDATE villes
                SET nom_ville = %s, code_ville = %s, region = %s, pays = %s, statut = %s
                WHERE id = %s
            """, (nom_ville, code_ville, region, pays, statut, id))

        conn.commit()
        return jsonify({"message": "Ville modifiée avec succès"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route("/api/supprimer/ville/<int:id>", methods=["DELETE"])
def delete_ville(id):
    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id FROM villes WHERE id = %s", (id,))
            ville = cursor.fetchone()

            if not ville:
                return jsonify({"error": "Ville non trouvée"}), 404

            cursor.execute("DELETE FROM villes WHERE id = %s", (id,))

        conn.commit()
        return jsonify({"message": "Ville supprimée avec succès"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(debug=True)