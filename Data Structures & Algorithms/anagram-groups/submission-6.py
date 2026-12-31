class Solution:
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