import json

import flask
from dns.message import make_response
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


@app.route('/add-room', methods=['POST'])
def add_room():
    data = request.json
    with sqlite3.connect('rooms.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO rooms (floor, beds, guestNum, price) VALUES (?, ?, ?, ?)
        """, (data['floor'], data['beds'], data['guestNum'], data['price']))

    return get_room()

@app.route('/room')
def get_room():
    with sqlite3.connect('rooms.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms')
        rooms = cursor.fetchall()
        data = json.dumps({'rooms': [
                {'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3], 'price': room[4]}
         for room in rooms]})
    return json.loads(data), 200

@app.route('/booking', methods=['POST'])
def booking():
    data = request.json
    room_id = data['roomId']
    with sqlite3.connect('rooms.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms WHERE roomId = ?', (room_id,))
        room = cursor.fetchone()
        print(room)
        if room is None:
            return jsonify(error='Room not found'), 409
        cursor.execute("""
        INSERT INTO booking (floor, beds, guestNum, price) VALUES (?, ?, ?, ?)
        """, (room[0], room[1], room[2], room[3]))
        cursor.execute("""
        DELETE FROM rooms WHERE roomId = ?
        """,(room_id,))
        response = json.dumps({
            'success': True,
            'bookedRoom': {
                'floor': room[0],
                'beds': room[1],
                'guestNum': room[2],
                'price': room[3]
            }
        })
        return json.loads(response), 200


if "__main__" == __name__:
    app.run(debug=True)
