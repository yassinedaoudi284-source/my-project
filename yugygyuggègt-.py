nums=[1,4,3,6,2,8,7]
j=0
for x in nums :
    if x>j :
        j=x
w=nums[0]
for x in nums :
    if x<w:
        w=x
for b in range(w,j) :
    if b not in nums:
        nums.append(b)
        print(f"the number not in nums is {b}")
print(f"this is a new nums{nums}")
    
    