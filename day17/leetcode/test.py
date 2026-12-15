def gen(numRows) :
    triangle = [[1]]
    if numRows == 0 :
        return []
    if numRows == 1 :
        return triangle
    triangle.append([1,1])
    if numRows == 2 :
        return triangle

    for i in range(2,numRows) :
        temp = [1]
        for j in range(1,len(triangle[i-1]))  :       
            temp.append(triangle[i-1][j-1]+ triangle[i-1][j])
        temp.append(1)
        triangle.append(temp)

    print("triangle - ", triangle)

gen(5)
#print(gen(n))