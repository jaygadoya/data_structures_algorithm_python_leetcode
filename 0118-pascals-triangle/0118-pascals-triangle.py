class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        output = []
        for i in range(1,numRows+1):
            temp = []
            for j in range(1,i+1):
                if j == 1 or j == i:
                    temp.append(1)
                else:
                    temp.append(output[i-1-1][j-1] + output[i-1-1][j-1-1])
            
            output.append(temp)
        return output
        