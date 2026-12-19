class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        product_except = []
        zeros_num = 0
        zero_idx = -1

        for i in range(len(nums)):
            if nums[i] == 0:
                zeros_num += 1
                zero_idx = i
            else:
                product *= nums[i]

        if zeros_num > 1:
            product_except = [0] * len(nums)
        elif zeros_num == 1:
            for i in range(len(nums)):
                if i == zero_idx:
                    product_except.append(product)
                else:
                    product_except.append(0)
        else:
            for i in range(len(nums)):
                product_except.append(product // nums[i])
        return product_except        