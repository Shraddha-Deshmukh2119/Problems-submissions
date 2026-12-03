class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars=[]

        for i in range(len(position)):
            car_position=position[i]
            car_speed=speed[i]
            cars.append([position[i],speed[i]])
        cars.sort(reverse=True)

        stack=[]
        for car in cars:
            car_position=car[0]
            car_speed=car[1]
            time=(target-car_position)/car_speed
            stack.append(time)

            if len(stack)>=2:
                current_time=stack[-1]
                previous_time=stack[-2]

                if current_time<=previous_time:
                    stack.pop()
        return len(stack)