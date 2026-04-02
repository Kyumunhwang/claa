from flask import Flask, render_template, jsonify
import pandas as pd
import json

app = Flask(__name__)

# 메인 페이지 (HTML 화면 보여주기)
@app.route('/')
def index():
    return render_template('index.html')

# [핵심] 버튼 클릭 시 실행될 데이터 변환 로직
@app.route('/update_data')
def update_data():
    try:
        # 1. 변경된 엑셀 파일 읽기
        df = pd.read_excel("timetable.xlsx")
        
        # 2. JSON으로 변환 (리스트 형태)
        # records 형태로 변환해야 자바스크립트가 바로 쓸 수 있습니다.
        df = df.fillna("")
        data_list = df.to_dict(orient="records")
        
        # 3. data.json 파일로 저장 (서버 기록용)
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(data_list, f, ensure_ascii=False, indent=2)
            
        # 4. 웹 브라우저로 변환된 데이터 바로 보내주기
        return jsonify(data_list)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)