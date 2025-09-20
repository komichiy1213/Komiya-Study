import pandas as pd
import re

# 関数定義

# 判定関数
def judge(row):
    use_match = row['品格'] in ['〇']
    tr_match = row['transmitter'] in ['QNX', 'Linux']
    re_match = row['receiver'] in ['QNX', 'Linux']
    
    if use_match == False and tr_match and re_match:
        return 'NG'
    elif tr_match and re_match:
        return 'NG'
    elif use_match == False:
        return 'NG'
    else:
        return 'OK'
    
def change_val(target_name, change_data, read_template, output_name):
    with open(read_template, 'r', encoding='utf-8') as f:
        text = f.readlines()
    # print(text)
        
    new_text = re.sub(target_name, change_data, ''.join(text))
    # print(new_text)

    with open(f'./logs/{output_name}.txt', 'w', encoding='utf-8') as f:
        f.write(new_text)


# 実行

# Excelファイルの読み込み
data = pd.read_excel('./read_file/test_network_data.xlsx', sheet_name='Sheet1', header=2, index_col=None, usecols="C,E:L,N")

print(data)
print(data.columns)

# 条件に基づいて判定列を追加
data['judge'] = data.apply(judge, axis=1)

print(data)

# NG判定行の削除
data = data[data['judge'] != 'NG']
data = data.drop(columns=['品格','judge'])

print(data)
print(data.columns)

# 通信方式ごとにデータを分割
data_tcp = data.dropna(subset=['transmitter(TCP)', 'receiver(TCP)'])
data_tcp = data_tcp.drop(columns=['transmitter(UDP)', 'receiver(UDP)'])

data_udp = data.dropna(subset=['transmitter(UDP)', 'receiver(UDP)'])
data_udp = data_udp.drop(columns=['transmitter(TCP)', 'receiver(TCP)']) 

print(data_tcp)
print(data_udp)

# 送信用・受信用にデータを分割
data_tcp_tr = data_tcp[data_tcp['receiver'] == 'CR52']
data_tcp_re = data_tcp[data_tcp['transmitter'] == 'CR52']

data_udp_tr = data_udp[data_udp['receiver'] == 'CR52']
data_udp_re = data_udp[data_udp['transmitter'] == 'CR52']

print(data_tcp_tr)
print(data_tcp_re)
print(data_udp_tr)
print(data_udp_re)


# データの書き出し
transmitter_val = data_tcp_tr.loc[data_tcp_tr.index == 0, 'transmitter'].values[0]
receiver_val = data_tcp_tr.loc[data_tcp_tr.index == 0, 'receiver'].values[0]

change_val('transmitter', transmitter_val, './template/template.txt', 'output')
change_val('receiver', receiver_val, './logs/output.txt', 'output')