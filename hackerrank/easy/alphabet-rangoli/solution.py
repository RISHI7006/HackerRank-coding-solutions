def print_rangoli(size):
    import string
    alpha = string.ascii_lowercase
    
    lines=[]
    
    for i in range(size):
        left=alpha[size-1:size-1-i:-1]
        middel=alpha[size-1-i:size]
        row="-".join(left+middel)
        lines.append(row.center(4 * size - 3, '-'))
        
    for i in range(size-2, -1, -1):
        lines.append(lines[i])
        
    print("\n".join(lines))
        


