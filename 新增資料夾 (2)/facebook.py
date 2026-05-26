import sys
sys.path.append(r"D:\Python311\Lib\site-packages")


import os
import time
import urllib.request
import networkx as nx

import os
import time
import urllib.request
import networkx as nx

url = "https://snap.stanford.edu/data/facebook_combined.txt.gz"
compressed_file = "facebook_combined.txt.gz"
decompressed_file = "facebook_combined.txt"

if not os.path.exists(decompressed_file):
    print("正在從 SNAP 下載 Facebook 資料集...")
    urllib.request.urlretrieve(url, compressed_file)
    
    import gzip
    import shutil
    with gzip.open(compressed_file, 'rb') as f_in:
        with open(decompressed_file, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    print("解壓縮完成。")

print("正在載入圖形結構...")
G = nx.read_edgelist(decompressed_file, nodetype=int)

num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()
avg_degree = (2 * num_edges) / num_nodes

print("-" * 40)
print(f"節點數 |V|: {num_nodes}")
print(f"邊數 |E|: {num_edges}")
print(f"平均度數 (Average Degree): {avg_degree:.2f}")
print("-" * 40)

start_node = list(G.nodes())[0]

print("開始執行 BFS...")
start_time = time.perf_counter()
bfs_edges = list(nx.bfs_edges(G, source=start_node))
bfs_time = (time.perf_counter() - start_time) * 1000 
print(f"BFS 執行時間: {bfs_time:.4f} ms")

print("開始執行 DFS...")
start_time = time.perf_counter()
dfs_edges = list(nx.dfs_edges(G, source=start_node))
dfs_time = (time.perf_counter() - start_time) * 1000  
print(f"DFS 執行時間: {dfs_time:.4f} ms")

print("-" * 40)
print(f"BFS/DFS 時間差: {abs(bfs_time - dfs_time):.4f} ms")