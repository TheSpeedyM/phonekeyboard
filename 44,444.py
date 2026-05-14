keypad = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
def printCombinations(combination, curr, output, n):
    if (curr == n):
        print(*output, sep="")
        return
    for i in range(len(keypad[combination[curr]])):
        output.append(keypad[combination[curr]][i])
        printCombinations(combination, curr + 1, output, n)
        output.pop()
        if (combination[curr] == 0 or combination[curr] == 1):
            return
        

combination = [4,4]
n = len(combination)
printCombinations(combination, 0, [], n)