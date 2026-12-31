from collections import defaultdict
import math

def cal(date):
    h,m =(map(int, date.split(':')))
    return h*60+m

def solution(fees, records):
    answer = []
    dic_record=defaultdict(list)
    for i in records:
        time, num, io=i.split()
        dic_record[num].append(time)
    dic_record=dict(sorted(dic_record.items()))
    print(dic_record)
    for value in dic_record.values():
        miniutes=0
        value.append('23:59')
        for i in range(0,len(value)-1,2):
            miniutes+=cal(value[i+1])-cal(value[i])
        if miniutes-fees[0]>0:
            result=fees[1]+fees[3]*math.ceil((miniutes-fees[0])/fees[2])
        else:
            result=fees[1]
        answer.append(result)
    return answer