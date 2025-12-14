
from tabulate import tabulate
def group_by_average(nums: list[int])->dict:
    katta = []
    kichik = []
    son = sum(nums) / len(nums)
    for i in nums:
        if son > i:
            katta.append(i)
        else:
            kichik.append(i)
    return { "katta":katta,"kichik": kichik}
            
nums = [2,7,4,9,10,5,3]
print(tabulate(group_by_average(nums), headers=["Kichik", "Katta"], tablefmt="fancy_grid"))
