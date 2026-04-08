import  os
import  sys
def get_max_events(win,lose1,lose2):
  list1=[]
  count=0
  sum1=0
  list1=[win[i]-lose1[i]-lose2[i] for i in range(n)]
  list1.sort(reverse=True)
  for x in list1:
    sum1+=x
    if sum1>0:
      count+=1
    else:
      break
  if count==0:
    return -1
  else:
    return count
n=int(sys.stdin.readline())
A=list(map(int,sys.stdin.readline().split()))
B=list(map(int,sys.stdin.readline().split()))
C=list(map(int,sys.stdin.readline().split()))
ans=max(get_max_events(A,B,C),get_max_events(B,A,C),get_max_events(C,A,B))
print(ans)
