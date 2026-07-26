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


if __name__ == '__main__':
    # 클라우드가 지정해주는 포트를 읽어오고, 없으면 5000번 사용
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
    @app.route('/api/queue-count', methods=['POST'])
def update_queue_count():
    data = request.get_json()
    print("받은 인원수:", data)
    return {"status": "success", "count": data.get("queue_count", 0)}
