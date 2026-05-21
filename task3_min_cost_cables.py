import heapq
def min_cost_cables(cables):
    heapq.heapify(cables)
    total_cost = 0
    while len(cables) > 1:
        a = heapq.heappop(cables)
        b = heapq.heappop(cables)
        cost = a + b
        total_cost += cost
        heapq.heappush(cables, cost)
    return total_cost
# Приклад використання
if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print("Мінімальна сума витрат:", min_cost_cables(cables))  # Очікувано: 29
