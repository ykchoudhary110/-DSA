class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.



        """
        low = 0
        mid = 0
        high = len(nums)-1
        while mid<=high:
            if nums[mid]==0:
                nums[low], nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[high]= nums[high], nums[mid]
                high-=1


        # low = 0
        # mid =0
        # high = len(nums)-1

        # while mid<=high: #usign equal to is really important here as it also help me sitution where high and low are on same pointer for refrence remove this equal to adn check run case 2 for better understanding

        #     if nums[mid] == 0:
        #         nums[low] , nums[mid] = nums[mid] , nums[low]
        #         low+=1
        #         mid+=1
        #     elif nums[mid] == 1:
        #         mid+=1

        #     # else: //condition hwehre nums[mid] == 2

        #     else:
        #         nums[mid] , nums[high] = nums[high] , nums[mid]
        #         high-=1
                
                
    