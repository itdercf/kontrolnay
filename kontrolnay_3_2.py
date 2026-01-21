winner_set = set()
max_bal = 0
sum_bal = 0
winner = {}
max_algebra = 0
max_geometry = 0
winner_2 = {}
s = ""
s2 = ""
s3 = ""
f = open("D:\ПАПКИ УЧЕНИКОВ\паршин артём\контрольная_3\контрольная.txt", "r")
for i in f:
    l = []
    l = i.split()
    winner_set.add(l[2])
    for i in winner_set:
        if i == l[2]:
            sum_bal = int(l[3]) + int(l[4])
            if sum_bal > max_bal:
                max_bal = sum_bal
                s = l[0] + " " + l[1]
                winner[s] = max_bal 
                sum_bal = 0
                s = ""
    if (int(l[3]) > max_algebra and int(l[4]) > max_geometry):
        max_algebra = int(l[3])
        max_geometry = int(l[4])
        s3 = str(max_algebra) +  " " + str(max_geometry)
        s2 = l[0] + " ", l[1] + " класс" + " " + l[2]
        winner_2[s2] = s3
        s3 = ""
        s2 = ""
f.close()
print(winner_set, "\n", winner)
print(winner_2)