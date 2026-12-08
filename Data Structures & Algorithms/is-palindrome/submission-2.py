class Solution:
    def isPalindrome(self, s: str) -> bool:
        first_idx = 0
        last_idx = len(s)-1

        while first_idx < last_idx:
            if not s[first_idx].isalnum():
                first_idx += 1
                continue
            if not s[last_idx].isalnum():
                last_idx -= 1
                continue
            if s[first_idx].lower() != s[last_idx].lower():
                return False
            
            first_idx += 1
            last_idx -= 1

        return True

                


            

            
            
            

        