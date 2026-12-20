# 2750 수 정렬하기
import sys
N = int(sys.stdin.readline())
nums = [int(sys.stdin.readline()) for _ in range(N)]

for i in range(N-1):
    min_index = nums.index(min(nums[i:]))
    nums[i], nums[min_index] = nums[min_index], nums[i]

for k in range(N):
    print(nums[k])         