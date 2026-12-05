class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars=[]
        for i in range(len(position)):
            cars.append((position[i],speed[i]))
        cars=sorted(cars)
        cars=cars[::-1]
        
        stack=[]
        for i,j in cars:
            time=(target-i)/j
            
            if len(stack)==0 or time > stack[-1]:
                stack.append(time)
        return len(stack)
        