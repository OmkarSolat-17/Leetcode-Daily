# LeetCode Daily

Daily LeetCode practice in Python, organized by topic. Each solution includes the approach, time complexity, and space complexity.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![LeetCode](https://img.shields.io/badge/LeetCode-Practice-FFA116?style=flat-square&logo=leetcode&logoColor=black)
![Status](https://img.shields.io/badge/Status-Active-2EA44F?style=flat-square)

## Overview

This repository tracks my daily DSA practice on LeetCode. Each problem is saved in the folder for its main topic, with a short explanation of the approach and its complexity. I'm working toward AI/ML engineering roles, so the aim is to build solid foundations that carry over to algorithm-heavy interviews.

## Repository Structure

```text
LeetCode-Daily/
├── Arrays/
│   ├── 0001_two_sum.py
│   ├── 0011_container_with_most_water.py
│   ├── 0026_remove_duplicates_from_sorted_array.py
│   ├── 0027_remove_element.py
│   ├── 0033_search_in_rotated_sorted_array.py
│   ├── 0035_search_insert_position.py
│   ├── 0066_plus_one.py
│   ├── 0075_sort_colors.py
│   ├── 0088_merge_sorted_array.py
│   ├── 0121_best_time_to_buy_and_sell_stock.py
│   ├── 0128_longest_consecutive_sequence.py
│   ├── 0136_single_number.py
│   ├── 0153_find_minimum_in_rotated_sorted_array.py
│   ├── 0167_two_sum_ii_input_array_is_sorted.py
│   ├── 0169_majority_element.py
│   ├── 0209_minimum_size_subarray_sum.py
│   ├── 0217_contains_duplicate.py
│   ├── 0219_contains_duplicate_ii.py
│   ├── 0238_product_of_array_except_self.py
│   ├── 0268_missing_number.py
│   ├── 0283_move_zeroes.py
│   ├── 0303_range_sum_query_immutable.py
│   ├── 0349_intersection_of_two_arrays.py
│   ├── 0350_intersection_of_two_arrays_ii.py
│   ├── 0485_max_consecutive_ones.py
│   ├── 0525_contiguous_array.py
│   ├── 0560_subarray_sum_equals_k.py
│   ├── 0643_maximum_average_subarray_i.py
│   ├── 0704_binary_search.py
│   ├── 0724_find_pivot_index.py
│   ├── 0904_fruit_into_baskets.py
│   ├── 0974_subarray_sums_divisible_by_k.py
│   ├── 1004_max_consecutive_ones_iii.py
│   ├── 1343_number_of_sub_arrays_of_size_k_and_average_greater_than_or_equal_to_threshold.py
│   ├── 1480_running_sum_of_1d_array.py
│   ├── 1732_find_the_highest_altitude.py
│   ├── 2053_kth_distinct_string_in_an_array.py
│   ├── 3842_toggle_light_bulbs.py
│   └── ...
├── BinarySearch/
│   ├── 0278_first_bad_version.py
│   └── 0374_guess_number_higher_or_lower.py
├── DynamicProgramming/
│   └── 0070_climbing_stairs.py
├── Math/
│   ├── 0009_palindrome_number.py
│   ├── 0069_sqrtx.py
│   ├── 0367_valid_perfect_square.py
│   ├── 2485_find_the_pivot_integer.py
│   └── 3894_traffic_signal_color.py
├── Stack/
│   ├── 0020_valid_parentheses.py
│   ├── 0682_baseball_game.py
│   └── 1047_remove_all_adjacent_duplicates_in_string.py
├── Strings/
│   ├── 0003_longest_substring_without_repeating_characters.py
│   ├── 0013_roman_to_integer.py
│   ├── 0014_longest_common_prefix.py
│   ├── 0028_find_the_index_of_the_first_occurrence_in_a_string.py
│   ├── 0049_group_anagrams.py
│   ├── 0058_length_of_last_word.py
│   ├── 0076_minimum_window_substring.py
│   ├── 0125_valid_palindrome.py
│   ├── 0205_isomorphic_strings.py
│   ├── 0242_valid_anagram.py
│   ├── 0344_reverse_string.py
│   ├── 0345_reverse_vowels_of_a_string.py
│   ├── 0387_first_unique_character_in_a_string.py
│   ├── 0392_is_subsequence.py
│   ├── 0424_longest_repeating_character_replacement.py
│   ├── 1844_replace_all_digits_with_characters.py
│   ├── 1876_substrings_of_size_three_with_distinct_characters.py
│   ├── 1961_check_if_string_is_a_prefix_of_array.py
│   ├── 2124_check_if_all_as_appears_before_all_bs.py
│   ├── 3884_first_matching_character_from_both_ends.py
│   └── ...
└── README.md
```

Topics are added as I start them. The full roadmap is in the Topic Coverage table below.

Files are named `NNNN_problem_name.py`, where `NNNN` is the LeetCode problem number.

## Solution Format

Every file follows the same layout:

```python
# Problem: 1. Two Sum
# Difficulty: Easy
# Pattern: Hash Map (complement lookup)
# Time: O(n)
# Space: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            if target - num in seen:
                return [seen[target - num], i]
            seen[num] = i
```

## Progress

Last updated: 2027-01-01

| Difficulty | Solved |
| :--------: | :----: |
|    Easy    |   51   |
|   Medium   |   17   |
|    Hard    |   1    |
| **Total**  | **69** |

### Topic Coverage

| Topic               | Solved | Status      |
| ------------------- | :----: | ----------- |
| Arrays              |   38   | In progress |
| Strings             |   20   | In progress |
| Math                |   5    | In progress |
| Stack               |   3    | In progress |
| Hashing             |   9    | In progress |
| Two Pointers        |   12   | In progress |
| Sliding Window      |   9    | In progress |
| Prefix Sum          |   7    | In progress |
| Binary Search       |   8    | In progress |
| Queue               |   0    | Planned     |
| Linked Lists        |   0    | Planned     |
| Trees               |   0    | Planned     |
| Graphs              |   0    | Planned     |
| Backtracking        |   0    | Planned     |
| Greedy              |   0    | Planned     |
| Dynamic Programming |   1    | In progress |

Arrays, Strings, Math, Stack, BinarySearch, and DynamicProgramming count files by folder (69 files total). Dynamic Programming counts the 1 file in DynamicProgramming/. BinarySearch contains 2 files; the Binary Search row tracks the pattern across all folders. Hashing, Two Pointers, Sliding Window, Prefix Sum, and Binary Search count solutions using those primary patterns and overlap with folder counts; do not add these pattern counts to the total. Other planned entries are not yet tracked as pattern counts.

Prefix Sum tracks explicit running-sum solutions: 303, 525, 560, 724, 974, 1480, and 1732. Prefix/suffix products (238) and the mathematical identity solution (2485) are excluded.

## Workflow

For each problem:

1. Read the statement and note the constraints.
2. Identify the pattern before writing code.
3. Write a working solution, then optimize it.
4. Record time and space complexity in the file header.
5. Commit with the problem number and title.

## Commit Convention

```text
Add 0001 Two Sum (Easy, Arrays)
```

## Running Locally

```bash
git clone https://github.com/OmkarSolat-17/LeetCode-Daily.git
cd LeetCode-Daily
python Arrays/0001_two_sum.py
```

## Author

**Omkar Solat** -
B.Tech CSE (AI/ML), 4th Semester

[GitHub](https://github.com/OmkarSolat-17) · [LinkedIn](https://www.linkedin.com/in/omkar-solat-os17/) · [LeetCode](https://leetcode.com/u/omkarsolat_17/) · [Portfolio](https://omkarsolat-17.github.io/portfolio/)
