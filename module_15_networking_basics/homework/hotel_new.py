import json

import flask
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


@app.route('/room', methods=['GET', 'POST', 'DELETE'])
def get_room():
    """
    Эндпоинт, возвращающий в зависимости от метода результат. GET - получение комнат, POST - добавление комнаты,
    DELETE - удаление комнаты
    """
    if request.method == 'GET':
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM rooms WHERE booked = 0')
            rooms = cursor.fetchall()
            data = json.dumps({'rooms': [
                {'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3], 'price': room[4]}
                for room in rooms]})
        return json.loads(data), 200
    elif request.method == 'POST':
        data = request.json
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO rooms (floor, beds, guestNum, price) VALUES (?, ?, ?, ?)
                """, (data['floor'], data['beds'], data['guestNum'], data['price']))
            result = json.dumps({'message': 'Room created', 'success': True})
        return json.loads(result), 201
    elif request.method == 'DELETE':
        data = request.json
        room_id = data['roomId']
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM rooms WHERE roomId = ?', (room_id,))
            room = cursor.fetchone()
            if room:
                cursor.execute("""
                       DELETE FROM rooms WHERE roomId = ?
                       """, (room_id,))
            else:
                return json.dumps({'message': 'Room not found', 'success': False}), 404
        return json.dumps({'message': 'Room deleted', 'success': True}), 200


@app.route('/booking', methods=['GET', 'POST', 'DELETE'])
def booking():
    """
    Эндпоинт, возвращающий в зависимости от метода результат. GET - получение бронирований, POST - добавление бронирования,
    DELETE - удаление бронирования
    """
    if request.method == 'GET':
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT * FROM booking
            """)
            results = cursor.fetchall()
            data = json.dumps({'bookings':
                                   [{'roomId': result[4], 'floor': result[0], 'guestNum': result[2], 'beds': result[1],
                                     'price': result[3]}
                                    for result in results]})
        return json.loads(data), 200
    elif request.method == 'POST':
        data = request.json
        room_id = data['roomId']
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM rooms WHERE roomId = ?', (room_id,))
            room = cursor.fetchone()
            if room is None:
                return jsonify(error='Room not found'), 409
            cursor.execute("""
            INSERT INTO booking (floor, beds, guestNum, price, id) VALUES (?, ?, ?, ?, ?)
            """, (room[1], room[2], room[3], room[4], room[0]))
            cursor.execute("""
            UPDATE rooms SET booked = 1 WHERE roomId = ?
            """, (room_id,))
            response = json.dumps({
                'success': True,
                'bookedRoom': {
                    'floor': room[1],
                    'beds': room[2],
                    'guestNum': room[3],
                    'price': room[4],
                    'roomId': room[0]
                }
            })
            return json.loads(response), 201
    elif request.method == 'DELETE':
        data = request.json
        room_id = data['roomId']
        with sqlite3.connect('rooms_new.db') as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM booking WHERE id = ?', (room_id,))
            room = cursor.fetchone()
            if room is None:
                return jsonify(error='Room not booking'), 404
            cursor.execute("""
                        UPDATE rooms SET booked = 0 WHERE roomId = ?
                        """, (room_id,))
            cursor.execute("""
                        DELETE FROM booking WHERE id = ?
                        """, (room_id,))
            return json.dumps({'message': 'Booking deleted', 'success': True}), 200


if "__main__" == __name__:
    with sqlite3.connect('rooms_new.db') as conn:
        cursor = conn.cursor()
        cursor.executescript("""
                CREATE TABLE IF NOT EXISTS 'booking'(
            floor INTEGER,
            beds INTEGER,
            guestNum INTEGER,
            price INTEGER,
            id INTEGER
        );
                CREATE TABLE IF NOT EXISTS 'rooms'(
            roomId INTEGER PRIMARY KEY,
            floor INTEGER,
            guestNum INTEGER,
            beds INTEGER,
            price INTEGER,
            booked INTEGER
        )
        """)
    app.run(debug=True)
