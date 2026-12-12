class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_lowercase_string : str = ""
        for i in s:
            if i.isalnum():
                new_lowercase_string = new_lowercase_string+i.lower()

        return new_lowercase_string == new_lowercase_string[::-1]
