def solution(record):
    answer = []
    dic={}
    for r in record:
        data = r.split()
        oper = data[0]
        uid = data[1]

        if oper=='Enter' or oper=='Change':
            nick=data[2]
            dic[uid]=nick

    for r in record:
        data = r.split()
        oper = data[0]
        uid = data[1]
    
        if oper=='Enter':
            answer.append(f'{dic[uid]}님이 들어왔습니다.')
        elif oper=='Leave':
            answer.append(f'{dic[uid]}님이 나갔습니다.')
    
    return answer