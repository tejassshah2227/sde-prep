# Input: n = 4, k = 2
# Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
# Explanation: There are 4 choose 2 = 6 total combinations.
# Note that combinations are unordered, i.e., [1,2] and [2,1] are considered to be the same combination.

def combine(self, n: int, k: int):
    res = []
    print(f"n:{n}, k : {k}")
    def backtrack(comb, start):
        if len(comb) == k:
            res.append(comb[:])
            print(f"\nres: {res}")
            return
        for num in range(start, n+1):
            comb.append(num)
            print(f"num={num}, comb={comb}")
            backtrack(comb, num +1)
            comb.pop()
            print(f"\nAfter Pop: {comb}")


# Given an array of distinct integers candidates and a target integer target, return a list of all unique combinations of candidates where the chosen numbers sum to target. You may return the combinations in any order.

# The same number may be chosen from candidates an unlimited number of times. Two combinations are unique if the frequency of at least one of the chosen numbers is different.

# The test cases are generated such that the number of unique combinations that sum up to target is less than 150 combinations for the given input.


def combinationSum(self, candidates, target):
    res = []
    def backtrack(start, combo, total):
        for i in range(start, len(candidates)):
            if total  == target:
                res.append(list(combo))
                return 
            if total > target:
                return
            
            combo.append(candidates[i])
            print(f"combo={combo}")
            backtrack(i, combo, candidates[i] + total)
            combo.pop()
            print(f"After pop: combo={combo}")
    backtrack(0,[], 0)
    return res

class Solution:
    def permute(self, nums):
        res = []
        
        def backtrack(curr):
            if len(nums) == len(curr):
                print(f"curr:[:]: {curr[:]}")
                res.append(curr[:])
                print(f"Res: {res}\n")
                return
            for num in nums:
                
                if num not in curr:
                    curr.append(num)
                    print(f"curr: {curr}")
                    backtrack(curr)
            
                    curr.pop()
                    print(f"After Pop(): {curr}")
        
        backtrack([])
        return res