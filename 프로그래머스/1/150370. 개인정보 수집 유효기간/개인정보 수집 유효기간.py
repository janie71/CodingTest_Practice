def cal(today, date, terms):
    #today>=date+terms 폐기
    terms=int(terms)
    ty, tm, td=map(int, today.split('.'))
    dy, dm, dd=map(int, date.split('.'))
    
    if (dm+terms)%12!=0:
        dy+=(dm+terms)//12
        dm=(dm+terms)%12
    else:
        dy+=(dm+terms)//12-1
        dm=12
    # print(ty, tm, td)
    # print(dy, dm, dd)
    if ty>dy:
        return 1
    elif ty<dy:
        return 0
    else:
        if tm>dm:
            return 1
        elif tm<dm:
            return 0
        else:
            if td>=dd:
                return 1
            else:
                return 0
    #파기해야되면 return 1

def solution(today, terms, privacies):
    answer = []
    dic_terms={}
    for sen in terms:
        alpha, num=sen.split()
        dic_terms[alpha]=num
    for i in range(len(privacies)):
        Date, alpha=privacies[i].split()
        if cal(today, Date, dic_terms[alpha])==1:
            answer.append(i+1)
    return answer