class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        left_size = (len(nums1) + len(nums2) + 1) // 2

        low = 0

        if len(nums1) > len(nums2):

            nums1, nums2 = nums2, nums1

        high = len(nums1)

        while low <= high:

            take1 = (low + high) // 2
            take2 = left_size - take1

            if take1 == 0:

                left1 = float('-inf')

            else:

                left1 = nums1[take1 - 1]
            
            if take1 == len(nums1):

                right1 = float('inf')

            else:

                right1 = nums1[take1]

            if take2 == 0:

                left2 = float('-inf')
            else:
                left2 = nums2[take2 - 1]

            if take2 == len(nums2):

                right2 = float('inf')

            else:

                right2 = nums2[take2]

            if left1 <= right2 and left2<= right1:

                if (len(nums1) + len(nums2)) % 2 != 0:

                    return max(left1, left2)
                else:

                    return (max(left1, left2) + min(right1, right2)) / 2

            else:

                if left1 > right2:

                    high = take1 - 1

                else:

                    low = take1 + 1

                    



        