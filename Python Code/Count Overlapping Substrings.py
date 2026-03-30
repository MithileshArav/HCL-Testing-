text="malayalam"
sub="la"
count=0
for i in range(len(text)-len(sub)+1):
    if text[i:i+len(sub)]==sub:
        count+=1
    print(f"Occurences: {count}")
