class Solution {
    public boolean hasDuplicate(int[] nums) {
        Map<Integer, Integer> temp = new HashMap<>();
        for (int i=0; i<nums.length; i++) {
            if (temp.containsKey(nums[i])) return true;
            temp.put(nums[i], 1);
        }
        return false;
    }
}