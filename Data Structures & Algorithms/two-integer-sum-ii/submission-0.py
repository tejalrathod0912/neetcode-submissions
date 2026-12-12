class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Store each number and its index while searching for complements.
        map_dict: dict[int, int] = {}

        # Check each number once and stop when its complement is found.
        for i, num in enumerate(numbers):
            complement = target - num

            if complement in map_dict:
                return [map_dict[complement]+1, i+1]

            # Save the number so it can match a later element.
            map_dict[num] = i

        # This is reached only if no valid pair exists.
        return []
            
            
