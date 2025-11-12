import json
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# JSON 파일을 읽어오는 헬퍼 함수
def load_project_data():
    try:
        with open('data/project_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# 1. 메인 페이지 라우트
@app.route('/')
def index():
    return render_template('index.html')

# 2. 개별 상세 페이지 라우트 5가지
@app.route('/subject')
def subject_page():
    data = load_project_data()
    # project_data.json에서 'subject' 키의 데이터를 추출하여 템플릿으로 전달
    return render_template('subject.html', info=data.get('subject', {}))

@app.route('/rationale')
def rationale_page():
    data = load_project_data()
    return render_template('rationale.html', info=data.get('rationale', {}))

@app.route('/features')
def features_page():
    data = load_project_data()
    return render_template('features.html', info=data.get('features', {}))

@app.route('/environment')
def environment_page():
    data = load_project_data()
    return render_template('environment.html', info=data.get('environment', {}))

@app.route('/team')
def team_page():
    data = load_project_data()
    return render_template('team.html', info=data.get('team', {}))

# 3. API 엔드포인트 (조건 4)
@app.route('/api/<key>', methods=['GET'])
def get_api_data(key):
    data = load_project_data()
    return jsonify(data.get(key, {}))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)