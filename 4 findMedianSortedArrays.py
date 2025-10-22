from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)
        count = m + n
        isOdd = count % 2

        medianIndex = count // 2
        if not isOdd:
           medianIndex -= 1

        median = []
        i = -1
        while True:
            i += 1
            nextNum = None

            if nums1 and nums2:
                if nums1[0] < nums2[0]:
                    nextNum = nums1.pop(0)
                else:
                    nextNum = nums2.pop(0)
            elif nums1:
                nextNum = nums1.pop(0)
            else: # nums2
                nextNum = nums2.pop(0)
            
            # Iterated past non-median values
            if i == medianIndex:
                median = nextNum
                
                if not isOdd:
                    if nums1 and nums2:
                        if nums1[0] < nums2[0]:
                            median += nums1.pop(0)
                        else:
                            median += nums2.pop(0)
                    elif nums1:
                        median += nums1.pop(0)
                    else: # nums2
                        median += nums2.pop(0)
                    median /= 2
                return median

solution = Solution()
assert(solution.findMedianSortedArrays([1,3], [2]) == 2)
assert(solution.findMedianSortedArrays([1,2], [3,4]) == (2+3)/2)