def solution(dirs):
    order_list=[]
    dx = [-1, 0, 1, 0]
    dy = [0, 1, 0, -1]
    
    # rows, cols = 5, 5
    x, y = 0,0
    for i in dirs:
        if i=='D':
            nx, ny=x+dx[3], y+dy[3]
            if -5<=nx<=5 and -5<=ny<=5:
                order_list.append(str(nx)+str(ny)+str(x)+str(y))
                x,y=nx,ny
        elif i=='U':
            nx, ny=x+dx[1], y+dy[1]
            if -5<=nx<=5 and -5<=ny<=5:
                order_list.append(str(x)+str(y)+str(nx)+str(ny))
                x,y=nx,ny
        elif i=='R':
            nx, ny=x+dx[2], y+dy[2]
            if -5<=nx<=5 and -5<=ny<=5:
                order_list.append(str(x)+str(y)+str(nx)+str(ny))
                x,y=nx,ny
        elif i=='L':
            nx, ny=x+dx[0], y+dy[0]
            if -5<=nx<=5 and -5<=ny<=5:
                order_list.append(str(nx)+str(ny)+str(x)+str(y))
                x,y=nx,ny
        
    # print(order_list)

    order_list=(set(order_list))
    
    return len(order_list)