from flask import Flask, request, jsonify, make_response
from flask_sqlalchemy import SQLAlchemy
import jwt
import datetime
import bcrypt
from functools import wraps

app = Flask(__name__)


app.config['SECRET_KEY'] = 'kunci_rahasia_super_aman' 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(80), nullable=False) 
    public_id = db.Column(db.String(50), unique=True)


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'x-access-token' in request.headers:
            token = request.headers['x-access-token']
        
        if not token:
            return jsonify({'message': 'Token hilang!'}), 401
        
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = User.query.filter_by(public_id=data['public_id']).first()
        except:
            return jsonify({'message': 'Token tidak valid!'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

@app.route('/register', methods=['POST'])
def signup():
    data = request.get_json()
    
    user_exist = User.query.filter_by(username=data['username']).first()
    if user_exist:
        return jsonify({'message': 'Username sudah terdaftar'}), 409

    hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())

    new_user = User(
        public_id=str(datetime.datetime.now().timestamp()), 
        username=data['username'], 
        password=hashed_password # Simpan versi hash, JANGAN plain text
    )
    db.session.add(new_user)
    db.session.commit()

    return jsonify({'message': 'Registrasi berhasil!'})

@app.route('/login', methods=['POST'])
def login():
    auth = request.get_json()

    if not auth or not auth.get('username') or not auth.get('password'):
        return make_response('Verifikasi gagal', 401)

    user = User.query.filter_by(username=auth['username']).first()

    if not user:
        return make_response('User tidak ditemukan', 401)

    if bcrypt.checkpw(auth['password'].encode('utf-8'), user.password):
        token = jwt.encode({
            'public_id': user.public_id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30) # Token kadaluarsa 30 menit
        }, app.config['SECRET_KEY'], algorithm="HS256")

        return jsonify({'token': token})

    return make_response('Password salah', 401)

@app.route('/dashboard', methods=['GET'])
@token_required
def dashboard(current_user):
    return jsonify({
        'message': f'Selamat datang di dashboard, {current_user.username}!',
        'status': 'Anda berhasil masuk area terproteksi.'
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)