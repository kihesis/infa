for x in '0123456789abcdefghijk':
    s1= int('82934'+x+'2',21)
    s2= int('2924'+x+x+'7',21)
    s3= int('67564'+x+'8',21)
    s=s1+s2+s3
    if s%20==0:
        print(s//20)
