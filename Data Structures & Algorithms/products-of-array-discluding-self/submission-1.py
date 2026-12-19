class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        product_except = []
        zeros_products = {}
        zero_appeared = False
        for i in range(len(nums)):
            if nums[i] == 0:
                tmp_product = product
                for j in range(i + 1, len(nums)):
                    tmp_product *= nums[j]
                zeros_products[i] = tmp_product
                zero_appeared = True
                break
            product *= nums[i]

        for i in range(len(nums)):
            if i in zeros_products:
                product_except.append(zeros_products[i])
            elif zero_appeared:
                product_except.append(0)
            else:
                product_except.append(product // nums[i])
        return product_except        