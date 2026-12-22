class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res =[]
        numbers.sort()

        l = 0
        r = len(numbers) - 1
        while l < r:
            add = numbers[l] + numbers[r]

            if add < target:
                l += 1
            elif add > target:
                r -= 1
            else:
                res.extend([l+1,r+1])
                break

        return res

        