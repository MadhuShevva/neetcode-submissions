
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = {}

        for i in range(len(speed)):
            cars[position[i]] = speed[i]

        x = sorted(cars.items())[::-1]

        for i in range(len(x)):
            dist = target - x[i][0]
            time = dist / x[i][1]

            if not stack or stack[-1] < time:
                stack.append(time)

        return len(stack)
