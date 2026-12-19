class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        product_except = []
        first_zero_idx = -1
        first_zero_val = 0
        zero_appeared = False
        
        for i in range(len(nums)):
            if nums[i] == 0:
                for j in range(i + 1, len(nums)):
                    product *= nums[j]
                first_zero_idx = i
                first_zero_val = product
                zero_appeared = True
                break
            product *= nums[i]

        for i in range(len(nums)):
            if i == first_zero_idx:
                product_except.append(first_zero_val)
            elif zero_appeared:
                product_except.append(0)
            else:
                product_except.append(product // nums[i])
        return product_except        