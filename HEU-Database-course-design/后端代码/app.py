# import caching as caching
from flask import Flask, jsonify, request
from sqlalchemy import text
from config import BaseConfig
from flask_sqlalchemy import SQLAlchemy
import auth
# from aliyunsms.sms_send import send_sms
import json
import random
import datetime
from redis import StrictRedis

# 创建redis对象
redis_store = StrictRedis(host=BaseConfig.REDIS_HOST, port=BaseConfig.REDIS_PORT, decode_responses=True)

# 跨域
from flask_cors import CORS
from flask_cors import cross_origin

app = Flask(__name__)
app.config.from_object(BaseConfig)
db = SQLAlchemy(app)
CORS(app)

# 检查数据库连接
with app.app_context():
    with db.engine.connect() as conn:
        rs = conn.execute(text("select 1"))
        print("数据库连接成功:", rs.fetchone())



# 辅助函数：从token获取用户信息
def get_token_user(token):
    try:
        data = auth.decode_func(token)
        return data
    except:
        return None

def get_user_id_from_token(token):
    user = get_token_user(token)
    if user:
        return user.get('id')
    return None

def get_user_role_from_token(token):
    user = get_token_user(token)
    if user:
        sql = text('SELECT role, band_id, fan_id FROM user WHERE user_id = :user_id')
        result = db.session.execute(sql, {'user_id': user.get('id')}).first()
        if result:
            return result[0], result[1], result[2]
    return None, None, None

# 用户登录
@app.route("/api/user/login", methods=["POST"])
@cross_origin()
def user_login():
    try:
        username = request.json.get("username", "").strip()
        password = request.json.get("password", "").strip()
        
        if not username or not password:
            return jsonify({"code": 1000, "msg": "用户名和密码不能为空"})
        
        sql = text('SELECT * FROM user WHERE (username = :username OR telephone = :username) AND password = :password')
        data = db.session.execute(sql, {'username': username, 'password': password}).first()
        
        if data:
            user = {
                'id': data[0],
                'username': data[1],
                'password': data[2],
                'telephone': data[3] if len(data) > 3 else None
            }
            token = auth.encode_func(user)
            role = data[4] if len(data) > 4 else 'fan'
            band_id = data[5] if len(data) > 5 else None
            fan_id = data[6] if len(data) > 6 else None
            
            return jsonify({
                "code": 200,
                "msg": "登录成功",
                "token": token,
                "role": role,
                "band_id": band_id,
                "fan_id": fan_id,
                "user_id": data[0]
            })
        else:
            return jsonify({"code": 1000, "msg": "用户名或密码错误"})
    except Exception as e:
        return jsonify({"code": 1000, "msg": f"登录失败: {str(e)}"})


# ==================== 管理员API ====================
# 管理员：所有数据的增删改查权限

# 管理员 - 乐队管理
@app.route("/api/admin/band", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_band():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM band')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'band_id': row[0],
                'band_name': row[1],
                'establish_data': str(row[2]) if row[2] else None,
                'band_intro': row[3],
                'captain_id': row[4],
                'member_count': row[5]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        band_name = rq.get('band_name')
        establish_data = rq.get('establish_data')
        band_intro = rq.get('band_intro', '')
        captain_id = rq.get('captain_id')
        
        sql = text('INSERT INTO band (band_name, establish_data, band_intro, captain_id, member_count) VALUES (:name, :date, :intro, :captain, 0)')
        db.session.execute(sql, {'name': band_name, 'date': establish_data, 'intro': band_intro, 'captain': captain_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        band_id = rq.get('band_id')
        band_name = rq.get('band_name')
        establish_data = rq.get('establish_data')
        band_intro = rq.get('band_intro')
        captain_id = rq.get('captain_id')
        
        sql = text('UPDATE band SET band_name=:name, establish_data=:date, band_intro=:intro, captain_id=:captain WHERE band_id=:id')
        db.session.execute(sql, {'name': band_name, 'date': establish_data, 'intro': band_intro, 'captain': captain_id, 'id': band_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        band_id = request.json.get('band_id')
        sql = text('DELETE FROM band WHERE band_id=:id')
        db.session.execute(sql, {'id': band_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 管理员 - 成员管理
@app.route("/api/admin/member", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_member():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM band_member')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'member_id': row[0],
                'member_name': row[1],
                'gender': row[2],
                'age': row[3],
                'role': row[4],
                'join_date': str(row[5]) if row[5] else None,
                'leave_date': str(row[6]) if row[6] else None,
                'band_id': row[7]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO band_member (member_name, gender, age, role, join_date, leave_date, band_id) VALUES (:name, :gender, :age, :role, :join_date, :leave_date, :band_id)')
        db.session.execute(sql, {
            'name': rq.get('member_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'role': rq.get('role'),
            'join_date': rq.get('join_date'),
            'leave_date': rq.get('leave_date'),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE band_member SET member_name=:name, gender=:gender, age=:age, role=:role, join_date=:join_date, leave_date=:leave_date, band_id=:band_id WHERE member_id=:id')
        db.session.execute(sql, {
            'id': rq.get('member_id'),
            'name': rq.get('member_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'role': rq.get('role'),
            'join_date': rq.get('join_date'),
            'leave_date': rq.get('leave_date'),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        member_id = request.json.get('member_id')
        sql = text('DELETE FROM band_member WHERE member_id=:id')
        db.session.execute(sql, {'id': member_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 管理员 - 专辑管理
@app.route("/api/admin/album", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_album():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM album')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'album_id': row[0],
                'album_name': row[1],
                'publish_date': str(row[2]) if row[2] else None,
                'album_intro': row[3],
                'band_id': row[4],
                'avg_score': float(row[5]) if row[5] else 0
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO album (album_name, publish_date, album_intro, band_id, avg_score) VALUES (:name, :date, :intro, :band_id, 0)')
        db.session.execute(sql, {
            'name': rq.get('album_name'),
            'date': rq.get('publish_date'),
            'intro': rq.get('album_intro', ''),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE album SET album_name=:name, publish_date=:date, album_intro=:intro, band_id=:band_id WHERE album_id=:id')
        db.session.execute(sql, {
            'id': rq.get('album_id'),
            'name': rq.get('album_name'),
            'date': rq.get('publish_date'),
            'intro': rq.get('album_intro'),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        album_id = request.json.get('album_id')
        sql = text('DELETE FROM album WHERE album_id=:id')
        db.session.execute(sql, {'id': album_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 管理员 - 歌曲管理
@app.route("/api/admin/song", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_song():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM song')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'song_id': row[0],
                'song_name': row[1],
                'song_writer': row[2],
                'album_id': row[3]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO song (song_name, song_writer, album_id) VALUES (:name, :writer, :album_id)')
        db.session.execute(sql, {
            'name': rq.get('song_name'),
            'writer': rq.get('song_writer', rq.get('lyricist', '') or rq.get('composer', '')),
            'album_id': rq.get('album_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE song SET song_name=:name, song_writer=:writer, album_id=:album_id WHERE song_id=:id')
        db.session.execute(sql, {
            'id': rq.get('song_id'),
            'name': rq.get('song_name'),
            'writer': rq.get('song_writer', rq.get('lyricist', '') or rq.get('composer', '')),
            'album_id': rq.get('album_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        song_id = request.json.get('song_id')
        sql = text('DELETE FROM song WHERE song_id=:id')
        db.session.execute(sql, {'id': song_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 管理员 - 演唱会管理
@app.route("/api/admin/concert", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_concert():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM concert')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'concert_id': row[0],
                'concert_name': row[1],
                'hold_date': str(row[2]) if row[2] else None,
                'location': row[3],
                'band_id': row[4]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO concert (concert_name, hold_date, location, band_id) VALUES (:name, :date, :location, :band_id)')
        db.session.execute(sql, {
            'name': rq.get('concert_name'),
            'date': rq.get('hold_date'),
            'location': rq.get('location', ''),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE concert SET concert_name=:name, hold_date=:date, location=:location, band_id=:band_id WHERE concert_id=:id')
        db.session.execute(sql, {
            'id': rq.get('concert_id'),
            'name': rq.get('concert_name'),
            'date': rq.get('hold_date'),
            'location': rq.get('location'),
            'band_id': rq.get('band_id')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        concert_id = request.json.get('concert_id')
        sql = text('DELETE FROM concert WHERE concert_id=:id')
        db.session.execute(sql, {'id': concert_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 管理员 - 歌迷管理
@app.route("/api/admin/fan", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def admin_fan():
    token = request.headers.get('token')
    role, _, _ = get_user_role_from_token(token)
    if role != 'admin':
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM fan')
        data = db.session.execute(sql).fetchall()
        result = []
        for row in data:
            result.append({
                'fan_id': row[0],
                'fan_name': row[1],
                'gender': row[2],
                'age': row[3],
                'occupation': row[4],
                'education': row[5]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO fan (fan_name, gender, age, occupation, education) VALUES (:name, :gender, :age, :occupation, :education)')
        db.session.execute(sql, {
            'name': rq.get('fan_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'occupation': rq.get('occupation', ''),
            'education': rq.get('education', '')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE fan SET fan_name=:name, gender=:gender, age=:age, occupation=:occupation, education=:education WHERE fan_id=:id')
        db.session.execute(sql, {
            'id': rq.get('fan_id'),
            'name': rq.get('fan_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'occupation': rq.get('occupation'),
            'education': rq.get('education')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        fan_id = request.json.get('fan_id')
        sql = text('DELETE FROM fan WHERE fan_id=:id')
        db.session.execute(sql, {'id': fan_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# ==================== 乐队用户API ====================
# 乐队用户可以维护自己的乐队信息、成员、专辑、歌曲、演唱会，查看歌迷和乐评

# 乐队用户 - 获取自己的乐队信息
@app.route("/api/band/info", methods=["GET", "PUT"])
@cross_origin()
def band_info():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM band WHERE band_id=:id')
        data = db.session.execute(sql, {'id': band_id}).first()
        if data:
            return jsonify({
                "code": 200,
                "data": {
                    'band_id': data[0],
                    'band_name': data[1],
                    'establish_data': str(data[2]) if data[2] else None,
                    'band_intro': data[3],
                    'captain_id': data[4],
                    'member_count': data[5]
                }
            })
        return jsonify({"code": 1000, "msg": "乐队信息不存在"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE band SET band_name=:name, establish_data=:date, band_intro=:intro WHERE band_id=:id')
        db.session.execute(sql, {
            'id': band_id,
            'name': rq.get('band_name'),
            'date': rq.get('establish_data'),
            'intro': rq.get('band_intro', '')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})


# 乐队用户 - 成员管理
@app.route("/api/band/member", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def band_member():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM band_member WHERE band_id=:id')
        data = db.session.execute(sql, {'id': band_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'member_id': row[0],
                'member_name': row[1],
                'gender': row[2],
                'age': row[3],
                'role': row[4],
                'join_date': str(row[5]) if row[5] else None,
                'leave_date': str(row[6]) if row[6] else None,
                'band_id': row[7]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO band_member (member_name, gender, age, role, join_date, leave_date, band_id) VALUES (:name, :gender, :age, :role, :join_date, :leave_date, :band_id)')
        db.session.execute(sql, {
            'name': rq.get('member_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'role': rq.get('role'),
            'join_date': rq.get('join_date') or datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'leave_date': rq.get('leave_date'),
            'band_id': band_id
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        # 验证成员是否属于该乐队
        check_sql = text('SELECT band_id FROM band_member WHERE member_id=:id')
        check_result = db.session.execute(check_sql, {'id': rq.get('member_id')}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('UPDATE band_member SET member_name=:name, gender=:gender, age=:age, role=:role, join_date=:join_date, leave_date=:leave_date WHERE member_id=:id')
        db.session.execute(sql, {
            'id': rq.get('member_id'),
            'name': rq.get('member_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'role': rq.get('role'),
            'join_date': rq.get('join_date'),
            'leave_date': rq.get('leave_date')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        member_id = request.json.get('member_id')
        # 验证成员是否属于该乐队
        check_sql = text('SELECT band_id FROM band_member WHERE member_id=:id')
        check_result = db.session.execute(check_sql, {'id': member_id}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('DELETE FROM band_member WHERE member_id=:id')
        db.session.execute(sql, {'id': member_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 乐队用户 - 专辑管理
@app.route("/api/band/album", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def band_album():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM album WHERE band_id=:id')
        data = db.session.execute(sql, {'id': band_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'album_id': row[0],
                'album_name': row[1],
                'publish_date': str(row[2]) if row[2] else None,
                'album_intro': row[3],
                'band_id': row[4],
                'avg_score': float(row[5]) if row[5] else 0
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO album (album_name, publish_date, album_intro, band_id, avg_score) VALUES (:name, :date, :intro, :band_id, 0)')
        db.session.execute(sql, {
            'name': rq.get('album_name'),
            'date': rq.get('publish_date'),
            'intro': rq.get('album_intro', ''),
            'band_id': band_id
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        # 验证专辑是否属于该乐队
        check_sql = text('SELECT band_id FROM album WHERE album_id=:id')
        check_result = db.session.execute(check_sql, {'id': rq.get('album_id')}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('UPDATE album SET album_name=:name, publish_date=:date, album_intro=:intro WHERE album_id=:id')
        db.session.execute(sql, {
            'id': rq.get('album_id'),
            'name': rq.get('album_name'),
            'date': rq.get('publish_date'),
            'intro': rq.get('album_intro')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        album_id = request.json.get('album_id')
        # 验证专辑是否属于该乐队
        check_sql = text('SELECT band_id FROM album WHERE album_id=:id')
        check_result = db.session.execute(check_sql, {'id': album_id}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('DELETE FROM album WHERE album_id=:id')
        db.session.execute(sql, {'id': album_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 乐队用户 - 歌曲管理
@app.route("/api/band/song", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def band_song():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        # 获取该乐队演唱的所有歌曲
        sql = text('SELECT s.* FROM song s INNER JOIN band_song bs ON s.song_id = bs.song_id WHERE bs.band_id=:id')
        data = db.session.execute(sql, {'id': band_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'song_id': row[0],
                'song_name': row[1],
                'song_writer': row[2],
                'album_id': row[3]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        song_id = rq.get('song_id')
        # 检查歌曲是否已关联
        check_sql = text('SELECT * FROM band_song WHERE band_id=:band_id AND song_id=:song_id')
        check_result = db.session.execute(check_sql, {'band_id': band_id, 'song_id': song_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "该歌曲已关联"})
        
        sql = text('INSERT INTO band_song (band_id, song_id) VALUES (:band_id, :song_id)')
        db.session.execute(sql, {'band_id': band_id, 'song_id': song_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'DELETE':
        song_id = request.json.get('song_id')
        sql = text('DELETE FROM band_song WHERE band_id=:band_id AND song_id=:song_id')
        db.session.execute(sql, {'band_id': band_id, 'song_id': song_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 乐队用户 - 获取专辑下的所有歌曲
@app.route("/api/band/album/songs", methods=["GET"])
@cross_origin()
def band_album_songs():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    album_id = request.args.get('album_id')
    if not album_id:
        return jsonify({"code": 1000, "msg": "缺少专辑ID"})
    
    # 验证专辑是否属于该乐队
    check_sql = text('SELECT band_id FROM album WHERE album_id=:id')
    check_result = db.session.execute(check_sql, {'id': album_id}).first()
    if not check_result or check_result[0] != band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    # 查询该专辑下的所有歌曲
    sql = text('SELECT * FROM song WHERE album_id=:album_id')
    data = db.session.execute(sql, {'album_id': album_id}).fetchall()
    result = []
    for row in data:
        result.append({
            'song_id': row[0],
            'song_name': row[1],
            'song_writer': row[2],
            'album_id': row[3]
        })
    return jsonify({"code": 200, "data": result})


# 乐队用户 - 演唱会管理
@app.route("/api/band/concert", methods=["GET", "POST", "PUT", "DELETE"])
@cross_origin()
def band_concert():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM concert WHERE band_id=:id')
        data = db.session.execute(sql, {'id': band_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'concert_id': row[0],
                'concert_name': row[1],
                'hold_date': str(row[2]) if row[2] else None,
                'location': row[3],
                'band_id': row[4]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        sql = text('INSERT INTO concert (concert_name, hold_date, location, band_id) VALUES (:name, :date, :location, :band_id)')
        db.session.execute(sql, {
            'name': rq.get('concert_name'),
            'date': rq.get('hold_date'),
            'location': rq.get('location', ''),
            'band_id': band_id
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        # 验证演唱会是否属于该乐队
        check_sql = text('SELECT band_id FROM concert WHERE concert_id=:id')
        check_result = db.session.execute(check_sql, {'id': rq.get('concert_id')}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('UPDATE concert SET concert_name=:name, hold_date=:date, location=:location WHERE concert_id=:id')
        db.session.execute(sql, {
            'id': rq.get('concert_id'),
            'name': rq.get('concert_name'),
            'date': rq.get('hold_date'),
            'location': rq.get('location')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})
    
    elif request.method == 'DELETE':
        concert_id = request.json.get('concert_id')
        # 验证演唱会是否属于该乐队
        check_sql = text('SELECT band_id FROM concert WHERE concert_id=:id')
        check_result = db.session.execute(check_sql, {'id': concert_id}).first()
        if not check_result or check_result[0] != band_id:
            return jsonify({"code": 1000, "msg": "权限不足"})
        
        sql = text('DELETE FROM concert WHERE concert_id=:id')
        db.session.execute(sql, {'id': concert_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "删除成功"})


# 乐队用户 - 查看自己的歌迷信息
@app.route("/api/band/fans", methods=["GET"])
@cross_origin()
def band_fans():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    sql = text('''
        SELECT DISTINCT f.* FROM fan f
        INNER JOIN fan_like_band flb ON f.fan_id = flb.fan_id
        WHERE flb.band_id = :band_id
    ''')
    data = db.session.execute(sql, {'band_id': band_id}).fetchall()
    result = []
    for row in data:
        result.append({
            'fan_id': row[0],
            'fan_name': row[1],
            'gender': row[2],
            'age': row[3],
            'occupation': row[4],
            'education': row[5]
        })
    return jsonify({"code": 200, "data": result})


# 乐队用户 - 查看自己专辑的乐评
@app.route("/api/band/reviews", methods=["GET"])
@cross_origin()
def band_reviews():
    token = request.headers.get('token')
    role, band_id, _ = get_user_role_from_token(token)
    if role != 'band' or not band_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    sql = text('''
        SELECT ar.*, a.album_name, f.fan_name 
        FROM album_review ar
        INNER JOIN album a ON ar.album_id = a.album_id
        INNER JOIN fan f ON ar.fan_id = f.fan_id
        WHERE a.band_id = :band_id
        ORDER BY ar.review_time DESC
    ''')
    data = db.session.execute(sql, {'band_id': band_id}).fetchall()
    result = []
    for row in data:
        result.append({
            'review_id': row[0],
            'album_id': row[1],
            'album_name': row[7] if len(row) > 7 else '',
            'fan_id': row[2],
            'fan_name': row[8] if len(row) > 8 else '',
            'review_content': row[3],
            'score': row[4],
            'review_time': str(row[5]) if row[5] else None
        })
    return jsonify({"code": 200, "data": result})


# ==================== 歌迷用户API ====================
# 歌迷用户可以维护个人信息、喜欢的乐队/专辑/歌曲/演唱会、查看和评论专辑、查看排名

# 歌迷用户 - 个人信息维护
@app.route("/api/fan/info", methods=["GET", "PUT"])
@cross_origin()
def fan_info():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('SELECT * FROM fan WHERE fan_id=:id')
        data = db.session.execute(sql, {'id': fan_id}).first()
        if data:
            return jsonify({
                "code": 200,
                "data": {
                    'fan_id': data[0],
                    'fan_name': data[1],
                    'gender': data[2],
                    'age': data[3],
                    'occupation': data[4],
                    'education': data[5]
                }
            })
        return jsonify({"code": 1000, "msg": "歌迷信息不存在"})
    
    elif request.method == 'PUT':
        rq = request.json
        sql = text('UPDATE fan SET fan_name=:name, gender=:gender, age=:age, occupation=:occupation, education=:education WHERE fan_id=:id')
        db.session.execute(sql, {
            'id': fan_id,
            'name': rq.get('fan_name'),
            'gender': rq.get('gender'),
            'age': rq.get('age'),
            'occupation': rq.get('occupation', ''),
            'education': rq.get('education', '')
        })
        db.session.commit()
        return jsonify({"code": 200, "msg": "修改成功"})


# 歌迷用户 - 喜欢的乐队管理
@app.route("/api/fan/like/band", methods=["GET", "POST", "DELETE"])
@cross_origin()
def fan_like_band():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('''
            SELECT b.* FROM band b
            INNER JOIN fan_like_band flb ON b.band_id = flb.band_id
            WHERE flb.fan_id = :fan_id
        ''')
        data = db.session.execute(sql, {'fan_id': fan_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'band_id': row[0],
                'band_name': row[1],
                'establish_data': str(row[2]) if row[2] else None,
                'band_intro': row[3],
                'captain_id': row[4],
                'member_count': row[5]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        band_id = rq.get('band_id')
        # 检查是否已喜欢
        check_sql = text('SELECT * FROM fan_like_band WHERE fan_id=:fan_id AND band_id=:band_id')
        check_result = db.session.execute(check_sql, {'fan_id': fan_id, 'band_id': band_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "已喜欢该乐队"})
        
        sql = text('INSERT INTO fan_like_band (fan_id, band_id) VALUES (:fan_id, :band_id)')
        db.session.execute(sql, {'fan_id': fan_id, 'band_id': band_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'DELETE':
        band_id = request.json.get('band_id')
        sql = text('DELETE FROM fan_like_band WHERE fan_id=:fan_id AND band_id=:band_id')
        db.session.execute(sql, {'fan_id': fan_id, 'band_id': band_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "取消喜欢成功"})


# 歌迷用户 - 喜欢的专辑管理
@app.route("/api/fan/like/album", methods=["GET", "POST", "DELETE"])
@cross_origin()
def fan_like_album():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('''
            SELECT a.* FROM album a
            INNER JOIN fan_like_album fla ON a.album_id = fla.album_id
            WHERE fla.fan_id = :fan_id
        ''')
        data = db.session.execute(sql, {'fan_id': fan_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'album_id': row[0],
                'album_name': row[1],
                'publish_date': str(row[2]) if row[2] else None,
                'album_intro': row[3],
                'band_id': row[4],
                'avg_score': float(row[5]) if row[5] else 0
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        album_id = rq.get('album_id')
        # 检查是否已喜欢
        check_sql = text('SELECT * FROM fan_like_album WHERE fan_id=:fan_id AND album_id=:album_id')
        check_result = db.session.execute(check_sql, {'fan_id': fan_id, 'album_id': album_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "已喜欢该专辑"})
        
        sql = text('INSERT INTO fan_like_album (fan_id, album_id) VALUES (:fan_id, :album_id)')
        db.session.execute(sql, {'fan_id': fan_id, 'album_id': album_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'DELETE':
        album_id = request.json.get('album_id')
        sql = text('DELETE FROM fan_like_album WHERE fan_id=:fan_id AND album_id=:album_id')
        db.session.execute(sql, {'fan_id': fan_id, 'album_id': album_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "取消喜欢成功"})


# 歌迷用户 - 喜欢的歌曲管理
@app.route("/api/fan/like/song", methods=["GET", "POST", "DELETE"])
@cross_origin()
def fan_like_song():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('''
            SELECT s.* FROM song s
            INNER JOIN fan_like_song fls ON s.song_id = fls.song_id
            WHERE fls.fan_id = :fan_id
        ''')
        data = db.session.execute(sql, {'fan_id': fan_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'song_id': row[0],
                'song_name': row[1],
                'song_writer': row[2],
                'album_id': row[3]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        song_id = rq.get('song_id')
        # 检查是否已喜欢
        check_sql = text('SELECT * FROM fan_like_song WHERE fan_id=:fan_id AND song_id=:song_id')
        check_result = db.session.execute(check_sql, {'fan_id': fan_id, 'song_id': song_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "已喜欢该歌曲"})
        
        sql = text('INSERT INTO fan_like_song (fan_id, song_id) VALUES (:fan_id, :song_id)')
        db.session.execute(sql, {'fan_id': fan_id, 'song_id': song_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'DELETE':
        song_id = request.json.get('song_id')
        sql = text('DELETE FROM fan_like_song WHERE fan_id=:fan_id AND song_id=:song_id')
        db.session.execute(sql, {'fan_id': fan_id, 'song_id': song_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "取消喜欢成功"})


# 歌迷用户 - 参加的演唱会管理
@app.route("/api/fan/concert", methods=["GET", "POST", "DELETE"])
@cross_origin()
def fan_concert():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'GET':
        sql = text('''
            SELECT c.* FROM concert c
            INNER JOIN fan_join_concert fjc ON c.concert_id = fjc.concert_id
            WHERE fjc.fan_id = :fan_id
        ''')
        data = db.session.execute(sql, {'fan_id': fan_id}).fetchall()
        result = []
        for row in data:
            result.append({
                'concert_id': row[0],
                'concert_name': row[1],
                'hold_date': str(row[2]) if row[2] else None,
                'location': row[3],
                'band_id': row[4]
            })
        return jsonify({"code": 200, "data": result})
    
    elif request.method == 'POST':
        rq = request.json
        concert_id = rq.get('concert_id')
        # 检查是否已参加
        check_sql = text('SELECT * FROM fan_join_concert WHERE fan_id=:fan_id AND concert_id=:concert_id')
        check_result = db.session.execute(check_sql, {'fan_id': fan_id, 'concert_id': concert_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "已参加该演唱会"})
        
        sql = text('INSERT INTO fan_join_concert (fan_id, concert_id) VALUES (:fan_id, :concert_id)')
        db.session.execute(sql, {'fan_id': fan_id, 'concert_id': concert_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "添加成功"})
    
    elif request.method == 'DELETE':
        concert_id = request.json.get('concert_id')
        sql = text('DELETE FROM fan_join_concert WHERE fan_id=:fan_id AND concert_id=:concert_id')
        db.session.execute(sql, {'fan_id': fan_id, 'concert_id': concert_id})
        db.session.commit()
        return jsonify({"code": 200, "msg": "取消参加成功"})


# 歌迷用户 - 查看所有乐队信息
@app.route("/api/fan/band/list", methods=["GET"])
@cross_origin()
def fan_band_list():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    keyword = request.args.get('keyword', '')
    if keyword:
        sql = text('SELECT * FROM band WHERE band_name LIKE :keyword')
        data = db.session.execute(sql, {'keyword': f'%{keyword}%'}).fetchall()
    else:
        sql = text('SELECT * FROM band')
        data = db.session.execute(sql).fetchall()
    
    result = []
    for row in data:
        result.append({
            'band_id': row[0],
            'band_name': row[1],
            'establish_data': str(row[2]) if row[2] else None,
            'band_intro': row[3],
            'captain_id': row[4],
            'member_count': row[5]
        })
    return jsonify({"code": 200, "data": result})


# 歌迷用户 - 查看所有专辑信息
@app.route("/api/fan/album/list", methods=["GET"])
@cross_origin()
def fan_album_list():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    keyword = request.args.get('keyword', '')
    if keyword:
        sql = text('SELECT * FROM album WHERE album_name LIKE :keyword')
        data = db.session.execute(sql, {'keyword': f'%{keyword}%'}).fetchall()
    else:
        sql = text('SELECT * FROM album')
        data = db.session.execute(sql).fetchall()
    
    result = []
    for row in data:
        result.append({
            'album_id': row[0],
            'album_name': row[1],
            'publish_date': str(row[2]) if row[2] else None,
            'album_intro': row[3],
            'band_id': row[4],
            'avg_score': float(row[5]) if row[5] else 0
        })
    return jsonify({"code": 200, "data": result})


# 歌迷用户 - 查看所有歌曲信息
@app.route("/api/fan/song/list", methods=["GET"])
@cross_origin()
def fan_song_list():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    keyword = request.args.get('keyword', '')
    if keyword:
        sql = text('SELECT * FROM song WHERE song_name LIKE :keyword')
        data = db.session.execute(sql, {'keyword': f'%{keyword}%'}).fetchall()
    else:
        sql = text('SELECT * FROM song')
        data = db.session.execute(sql).fetchall()
    
    result = []
    for row in data:
        result.append({
            'song_id': row[0],
            'song_name': row[1],
            'song_writer': row[2],
            'album_id': row[3]
        })
    return jsonify({"code": 200, "data": result})


# 歌迷用户 - 查看所有演唱会信息
@app.route("/api/fan/concert/list", methods=["GET"])
@cross_origin()
def fan_concert_list():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    keyword = request.args.get('keyword', '')
    if keyword:
        sql = text('SELECT * FROM concert WHERE concert_name LIKE :keyword')
        data = db.session.execute(sql, {'keyword': f'%{keyword}%'}).fetchall()
    else:
        sql = text('SELECT * FROM concert')
        data = db.session.execute(sql).fetchall()
    
    result = []
    for row in data:
        result.append({
            'concert_id': row[0],
            'concert_name': row[1],
            'hold_date': str(row[2]) if row[2] else None,
            'location': row[3],
            'band_id': row[4]
        })
    return jsonify({"code": 200, "data": result})


# 歌迷用户 - 查看专辑排名
@app.route("/api/fan/album/ranking", methods=["GET"])
@cross_origin()
def fan_album_ranking():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    sql = text('SELECT * FROM album_ranking ORDER BY ranking')
    data = db.session.execute(sql).fetchall()
    result = []
    for row in data:
        result.append({
            'ranking': row[0],
            'album_id': row[1],
            'album_name': row[2],
            'avg_score': float(row[3]) if row[3] else 0,
            'review_count': row[4]
        })
    return jsonify({"code": 200, "data": result})


# 歌迷用户 - 查看专辑详情（包括评论）
@app.route("/api/fan/album/detail", methods=["GET"])
@cross_origin()
def fan_album_detail():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    album_id = request.args.get('album_id')
    if not album_id:
        return jsonify({"code": 1000, "msg": "缺少参数"})
    
    # 获取专辑信息
    sql = text('SELECT * FROM album WHERE album_id=:id')
    album_data = db.session.execute(sql, {'id': album_id}).first()
    if not album_data:
        return jsonify({"code": 1000, "msg": "专辑不存在"})
    
    album_info = {
        'album_id': album_data[0],
        'album_name': album_data[1],
        'publish_date': str(album_data[2]) if album_data[2] else None,
        'album_intro': album_data[3],
        'band_id': album_data[4],
        'avg_score': float(album_data[5]) if album_data[5] else 0
    }
    
    # 获取该专辑的所有评论
    review_sql = text('''
        SELECT ar.*, f.fan_name 
        FROM album_review ar
        INNER JOIN fan f ON ar.fan_id = f.fan_id
        WHERE ar.album_id = :album_id
        ORDER BY ar.review_time DESC
    ''')
    review_data = db.session.execute(review_sql, {'album_id': album_id}).fetchall()
    reviews = []
    for row in review_data:
        reviews.append({
            'review_id': row[0],
            'album_id': row[1],
            'fan_id': row[2],
            'fan_name': row[6] if len(row) > 6 else '',
            'review_content': row[3],
            'score': row[4],
            'review_time': str(row[5]) if row[5] else None
        })
    
    return jsonify({
        "code": 200,
        "data": {
            'album': album_info,
            'reviews': reviews
        }
    })


# 歌迷用户 - 评论和评分专辑
@app.route("/api/fan/album/review", methods=["POST", "PUT"])
@cross_origin()
def fan_album_review():
    token = request.headers.get('token')
    role, _, fan_id = get_user_role_from_token(token)
    if role != 'fan' or not fan_id:
        return jsonify({"code": 1000, "msg": "权限不足"})
    
    if request.method == 'POST':
        rq = request.json
        album_id = rq.get('album_id')
        review_content = rq.get('review_content', '')
        score = rq.get('score')
        
        if not album_id or not score:
            return jsonify({"code": 1000, "msg": "缺少必要参数"})
        
        if score < 0 or score > 10:
            return jsonify({"code": 1000, "msg": "评分必须在0-10之间"})
        
        # 检查是否已经评论过
        check_sql = text('SELECT * FROM album_review WHERE fan_id=:fan_id AND album_id=:album_id')
        check_result = db.session.execute(check_sql, {'fan_id': fan_id, 'album_id': album_id}).first()
        if check_result:
            return jsonify({"code": 1000, "msg": "您已经评论过该专辑"})
        
        # 插入评论
        sql = text('INSERT INTO album_review (album_id, fan_id, review_content, score, review_time) VALUES (:album_id, :fan_id, :content, :score, :time)')
        review_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        db.session.execute(sql, {
            'album_id': album_id,
            'fan_id': fan_id,
            'content': review_content,
            'score': score,
            'time': review_time
        })
        db.session.commit()
        
        # 更新专辑平均分
        update_score_sql = text('''
            UPDATE album SET avg_score = (
                SELECT AVG(score) FROM album_review WHERE album_id = :album_id
            ) WHERE album_id = :album_id
        ''')
        db.session.execute(update_score_sql, {'album_id': album_id})
        db.session.commit()
        
        return jsonify({"code": 200, "msg": "评论成功"})
    
    elif request.method == 'PUT':
        rq = request.json
        album_id = rq.get('album_id')
        review_content = rq.get('review_content', '')
        score = rq.get('score')
        
        if not album_id or not score:
            return jsonify({"code": 1000, "msg": "缺少必要参数"})
        
        if score < 0 or score > 10:
            return jsonify({"code": 1000, "msg": "评分必须在0-10之间"})
        
        # 更新评论
        sql = text('UPDATE album_review SET review_content=:content, score=:score, review_time=:time WHERE fan_id=:fan_id AND album_id=:album_id')
        review_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        db.session.execute(sql, {
            'fan_id': fan_id,
            'album_id': album_id,
            'content': review_content,
            'score': score,
            'time': review_time
        })
        db.session.commit()
        
        # 更新专辑平均分
        update_score_sql = text('''
            UPDATE album SET avg_score = (
                SELECT AVG(score) FROM album_review WHERE album_id = :album_id
            ) WHERE album_id = :album_id
        ''')
        db.session.execute(update_score_sql, {'album_id': album_id})
        db.session.commit()
        
        return jsonify({"code": 200, "msg": "修改成功"})


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port='5000')
    # 开启了debug模式
