class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        required_before = [0] * n
        for must_come_first, node in edges:
            required_before[node] |= 1 << must_come_first
        total_subsets = 1 << n
        best_profit_for_placed = [-1] * total_subsets
        best_profit_for_placed[0] = 0
        for placed_nodes in range(total_subsets):
            current_profit = best_profit_for_placed[placed_nodes]
            if current_profit == -1:
                continue
            next_position = placed_nodes.bit_count() + 1
            for candidate_node in range(n):
                candidate_bit = 1 << candidate_node
                already_placed = placed_nodes & candidate_bit
                dependencies_met = (
                    placed_nodes & required_before[candidate_node]
                ) == required_before[candidate_node]
                if not already_placed and dependencies_met:
                    updated_placed_nodes = placed_nodes | candidate_bit
                    updated_profit = (
                        current_profit + score[candidate_node] * next_position
                    )
                    if updated_profit > best_profit_for_placed[updated_placed_nodes]:
                        best_profit_for_placed[updated_placed_nodes] = updated_profit
        return best_profit_for_placed[-1]