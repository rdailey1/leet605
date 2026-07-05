    # def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
    #     if(n > len(flowerbed)):
    #         return False
        
    #     if (len(flowerbed) == 1 and flowerbed[0] == 0 and n <= 1):
    #         return True
    #     elif (len(flowerbed) == 1 and flowerbed[0] == 0 and n>1):
    #         return False

    #     if (len(flowerbed) == 1 and flowerbed[0] == 1 and n == 0):
    #         return True
    #     elif (len(flowerbed) == 1 and flowerbed[0] ==1 and n > 0):
    #         return False

    #     for i in range(0,len(flowerbed),1):
    #         print(i)
    #         if(i == 0):
    #             if(flowerbed[i+1] == 0 and flowerbed[i] == 0):
    #                 n-=1
    #                 flowerbed[i] = 1
    #         elif(i == len(flowerbed)-1):
    #             if(flowerbed[i-1] == 0 and flowerbed[i]==0):
    #                 n-=1
    #                 flowerbed[i] = 1
    #         else:
    #             if(flowerbed[i-1] == 0 and flowerbed[i+1] ==0 and flowerbed[i] == 0):
    #                 print("reached")
    #                 n-=1
    #                 flowerbed[i] = 1
    #     return True if n <= 0 else False

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        count = 0
        for i in range(len(flowerbed)):
            # Check if the current plot is empty.
            if flowerbed[i] == 0:
                # Check if the left and right plots are empty.
                empty_left_plot = (i == 0) or (flowerbed[i - 1] == 0)
                empty_right_lot = (i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0)
                
                # If both plots are empty, we can plant a flower here.
                if empty_left_plot and empty_right_lot:
                    flowerbed[i] = 1
                    count += 1
                    
        return count >= n