from flask import Flask, jsonify, request
import sqlite3

con = sqlite3.connect("players.db")
cur = con.cursor()
cur.execute("""
            CREATE TABLE IF NOT EXISTS players (
            
            name TEXT PRIMARY KEY,
            balance INTEGER

            )
        """)
con.commit()
con.close()

app = Flask(__name__)

@app.route('/players',methods=['GET'])
def return_players():

    con = sqlite3.connect("players.db")
    cur = con.cursor()
    players_dict = {"players": []}

    players = cur.execute("SELECT name, balance FROM players").fetchall()

    for player in players:
        players_dict["players"].append({"name": player[0], "balance": player[1]})

    return jsonify(players_dict)

@app.route('/players', methods=['POST'])
def create_player():

    con = sqlite3.connect("players.db")
    cur = con.cursor()

    data = request.get_json()

    if "name" not in data or "balance" not in data:
        return jsonify({"error": "name or balance not found in query."}), 400
    elif data["name"] == None or data["balance"] == None:
        return jsonify({"error": "one or more fields empty."}), 400
    elif type(data["name"]) != str or type(data["balance"]) != int:
        return jsonify({"error": "wrong types passed."}), 400
    else:
        try:
            cur.execute("INSERT INTO players VALUES (?, ?)", (data["name"], data["balance"]))
        except sqlite3.IntegrityError:
            return jsonify({"error": "name already exists"}), 400
        else:
            con.commit()
            con.close()
            return jsonify({"message": f"Player {data['name']} created successfully."}), 201


@app.route('/players/<name>', methods=['PUT'])
def update_player(name):
    con = sqlite3.connect("players.db")
    cur = con.cursor()
    data = request.get_json()

    if "balance" not in data:
        return jsonify({"error": "balance key not provided."}), 400
    elif data["balance"] == None:
        return jsonify({"error": "balance not provided."}), 400
    elif type(data["balance"]) != int:
        return jsonify({"error": "balance not an int."}), 400
    else:
        cur.execute("UPDATE players SET balance = ? WHERE name = ?", (data["balance"], name))
        con.commit()
        con.close()
        return jsonify({"message": f"{name}'s balance updated to {data['balance']}."}), 200


@app.route('/players/<name>', methods=['DELETE'])
def delete_player(name):
    con = sqlite3.connect("players.db")
    cur = con.cursor()
    
    cur.execute("DELETE FROM players WHERE name = ?", (name,))
    con.commit()

    if cur.rowcount == 0:
        return jsonify({"error": "user not found"}), 404
    elif cur.rowcount == 1:
        return jsonify({"message": f"Player {name} has been deleted."}), 200
    else:
        return jsonify({"message": "something unexpected happened"}), 400

@app.route('/players/<name>', methods=['GET'])
def get_player(name):
    con = sqlite3.connect("players.db")
    cur = con.cursor()
    result = cur.execute("SELECT name, balance FROM players WHERE name = ?", (name,)).fetchone()
    
    if result is None:
        return jsonify({"error": "player not found"}), 404
    else:
        player = {"name": result[0], "balance": result[1]}
        return jsonify(player), 200
            

if __name__ == '__main__':
    app.run(debug=True)


