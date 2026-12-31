class Solution:
    # def is_anagram(self, s: str, t: str) -> bool:
    #     if len(s) != len(t):
    #         return False
    #     count_s, count_t = {}, {}
    #     for ch in s:
    #         count_s[ch] = count_s.get(ch,0) + 1
    #     for ch in t:
    #         count_t[ch] = count_t.get(ch,0) + 1
    #     return count_t == count_s

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # output = []
        # seen = set()
        # str_ch_freq_dict = {}
        # for string in strs:
        #     ch_freq_dict = {}
        #     for ch in string:
        #         ch_freq_dict[ch] = ch_freq_dict.get(ch, 0) + 1
        #     str_ch_freq_dict[string] = ch_freq_dict
        # print(str_ch_freq_dict)
        # for i in range(len(strs)):
        #     if strs[i] in seen:
        #         continue
        #     sublist = [strs[i]]
        #     seen.add(strs[i])
        #     for j in range(i+1, len(strs)):
        #         if str_ch_freq_dict[strs[i]] == str_ch_freq_dict[strs[j]]:
        #             sublist.append(strs[j])
        #             seen.add(strs[j])
            
        #     output.append(sublist)
        # return output

        groups = {}
        for string in strs:
            count = [0] * 26
            for ch in string:
                index = ord(ch) - ord('a')
                count[index] += 1
            key = tuple(count)
            if key not in groups:
                groups[key] = []
            groups[key].append(string)
        return list(groups.values())

        # char_freq_dict = {}
        # for string in strs:
        #     tup_char_freq = tuple(str_char_freq_dict[string])
        #     if char_freq_dict.get(tup_char_freq) is None:
        #         char_freq_dict[tup_char_freq] = [string]
        #     else:
        #         char_freq_dict[tup_char_freq].append(string)
        # output = [values for values in char_freq_dict.values()]
        # return output


        