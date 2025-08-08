def depthSum(nestedList) -> int:

    def dfs(nested_list, depth):
        total = 0
        for element in nested_list:
            print(f"element={element}")
            if isinstance(element, int):
                total += element * depth
            else:
                total += dfs(element, depth +1)
            print(f"total={total}\n\n")
        return total
    return dfs(nestedList, 1)

sum_  = depthSum([[1,1],2,[1,1]])
print(f"Sum={sum_}")