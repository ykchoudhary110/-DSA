class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
#so basically if mid value has 0 then repace it with low since it shoudl be starting of list that is swap mid with low(that is starting of the list) and increse mid and low by 1 since one zero is there in beggining of the list
if nums[mid]==1 that means it is correctly standing on its own positon so leave it as it is and jsut increse mid by 1
#if mid ==2 that it shodl be last of the list so replace it with the high value and decarese high by 1 since already last is correct mid should remain same as a new swapped element coudl be zero or one so need to be checked agian maybe
        """
        left = 0 
        mid = 0
        right = len(nums)-1
        while mid<=right:#no left in place of mid as mid represents current elements and right represent the unsorted element that why mid<=right
            if nums[mid]==0:
                nums[left],nums[mid]= nums[mid], nums[left]
                left+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[right]= nums[right], nums[mid]
                right-=1

  
#done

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
                
                
    