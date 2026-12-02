# frutit =['apple','banana','cheeri']
# frutit.append('orange')
# print (frutit)
vadivalu=["snkebabu","sunapana","subash"]
def find_common_prefix(vadivalu):
    if len(vadivalu)==0:
     return ""
    prefix = vadivalu[0]
    for i in range(1,len(vadivalu)):
        while vadivalu[i].find(prefix) !=0:
            prefix = prefix[0 : len(prefix) -1]
            if prefix == "":
             return ""
            return(prefix)
        print(find_common_prefix(vadivalu))