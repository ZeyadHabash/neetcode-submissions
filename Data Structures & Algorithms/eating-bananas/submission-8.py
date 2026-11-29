class Solution:

    def test(self, piles: List[int], h: int, k : int) -> bool:
        if k == 0:
            return False
        for bannana in piles:
            h -= math.ceil(bannana/k)
            if h < 0:
                return False # k is too low, no hours left
        return True # k works (uses <= h hours)

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k is bound between 2 values
        # sum(piles)//h <= k <= sum(piles)  
        # we can do binary search and at each step try the value we found
        # then if it's smaller than h we move the lower bound ( this wont happen )
        # if it's larger we move the upper bound 

        # the problem i had was setting an incorrect upper bound
        # the upper bound is actually the max value in piles not the sum
        # because if we can eat the biggest pile in 1 hour this means we can eat all other piles in 1 hour as well
        # dumb mistake, take care next time

        upper = max(piles)
        lower = max(piles) // h
        last_mid = 0

        while lower <= upper:
            mid = lower + (upper-lower) // 2

            
            comp = self.test(piles,h,mid)
            if not comp: 
                lower = mid + 1
            else:
                upper = mid - 1
                last_mid = mid

        return last_mid
                

                 