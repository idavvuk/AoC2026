from collections  import defaultdict, Counter
#count the number of times an ID appears
# put count in list
# sort list
# multiply first 3 entries

#Part 1
with open('input_day1.txt', 'r') as f: 
    input = f.readlines()

def remove_newlines(entries):
    return [entry.rstrip('\r\n') for entry in entries]
input = remove_newlines(input)

#get frequency
ids = (id for id in input if id[:1])
c = Counter(ids)

top_three_counts = c.most_common(3) #get the three most common ids and their frequency
top_three_ids =  [x[0] for x in top_three_counts] #get the top 3 ids
top_three_ids = [int(x) for x in top_three_ids] #convert to ints

def mult_ids(ids):
    sum = 1
    for i in ids: 
        sum = sum * i 
    return sum

print(mult_ids(top_three_ids))


#Part 2
bottom_three_counts = c.most_common()[:-4:-1]
bottom_three_ids = [x[0] for x in bottom_three_counts]
bottom_three_ids = [int(x) for x in bottom_three_ids] #convert to ints

print(mult_ids(bottom_three_ids))

