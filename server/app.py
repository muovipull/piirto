from flask import Flask
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# cors_allowed_origins="*" on tärkeä, jotta selain sallii yhteyden pelistä
socketio = SocketIO(app, cors_allowed_origins="*")

@socketio.on('connect')
def test_connect():
    print('Pelaaja yhdistetty!')

@socketio.on('draw_point')
def handle_draw(data):
    # Lähetetään piste kaikille muille paitsi lähettäjälle
    emit('draw_update', data, broadcast=True, include_self=False)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)