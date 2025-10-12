from flask import Flask, send_from_directory
import os

# 專案根目錄（app.py 所在位置）
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__, static_folder='static')

# 回傳 index.html（還是從 static 裡拿）
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# 提供 undirected_graph.csv（從 BASE_DIR 取）
@app.route('/undirected_graph.csv')
def serve_graph_csv():
    return send_from_directory(BASE_DIR, 'undirected_graph.csv')

# 提供 louvain_partition_undirected.csv（從 BASE_DIR 取）
@app.route('/louvain_partition_undirected.csv')
def serve_partition_csv():
    return send_from_directory(BASE_DIR, 'louvain_partition_undirected.csv')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)