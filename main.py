import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 모든 도메인에서 접속 허용

current_people_count = 0


@app.route('/api/get-count', methods=['GET'])
def get_count():
    return jsonify({'count': current_people_count})


@app.route('/api/update-count', methods=['POST'])
def update_count():
    global current_people_count
    data = request.get_json()
    current_people_count = data.get('count', 0)
    return jsonify({'status': 'success', 'count': current_people_count})


# -------------------------------------------------------------
# 파이썬 카메라/테스트 코드에서 보낸 데이터를 받는 엔드포인트
# -------------------------------------------------------------
@app.route('/api/queue-count', methods=['POST'])
def update_queue_count():
    global current_people_count
    data = request.get_json() or {}
    
    # queue_count 키 또는 count 키 둘 다 대응하도록 설정
    count = data.get('queue_count', data.get('count', 0))
    current_people_count = count
    
    print("받은 인원수:", current_people_count)
    return jsonify({'status': 'success', 'count': current_people_count})


# app.run()은 반드시 코드 맨 마지막에 위치해야 합니다!
if __name__ == '__main__':
    # 클라우드가 지정해주는 포트를 읽어오고, 없으면 5000번 사용
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
