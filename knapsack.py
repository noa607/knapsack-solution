# 品物のデータ(品物番号, 容量, 値段) の組み合わせをリストで管理
items=[(1,4,6),(2,8,12),(3,3,4),
      (4,5,3),(5,9,7),(6,2,1),
      (7,3,3),(8,1,2),(9,5,7),
      (10,2,3),(11,4,4),(12,2,2),
      (13,7,10),(14,10,13),(15,3,3),
      (16,13,13),(17,11,14),(18,8,9)]

max_capacity = 45  # ナップサックに入れられる限界の容量
n = len(items)     # 品物の総数

# これまでに見つけた「最高記録」を保存する変数
best_value = 0          # 最高値段の記録用
best_combination = []   # そのときの品物の番号リスト
best_weight = 0         # そのときの合計容量

for i in range(2**n):# 2のn乗回総当たり
        current_value = 0  # 今回の値段の記録用
        current_combination = [] # そのときの品物の番号リスト
        current_weight = 0 # そのときの合計容量
        binary_string = bin(i)[2:].zfill(n)# iを2進数に変換しn桁にする

        for j in range(n):
            if binary_string[j] == '1': # 文字列の j 番目が '1'の場合だけ実行
                # 品物のリストから、j番目の番号、容量、値段をバラして取り出す
                item_no, weight, value = items[j]
                
                current_weight += weight             # 容量を足す
                current_value += value               # 値段を足す
                current_combination.append(item_no)  # 品物の番号を記録
        
        if current_weight <= max_capacity:# 今回の組み合わせが最大容量を超えてなくて
            
            if current_value > best_value:# 過去の組み合わせより値段が高ければ
                # 新しい最高記録として、すべてのデータを上書き保存する
                best_value = current_value
                best_weight = current_weight
                best_combination = current_combination
               
print("最高値段", best_value)
print("最大容量", best_weight)
print("組み合わせ", best_combination)
#変更