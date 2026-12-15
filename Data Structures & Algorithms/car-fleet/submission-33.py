class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1
        cars = sorted(zip(position,speed), reverse=True)
        timeOfArrival = 0
        result = []

        for position, speed in cars:
            result.append((target - position) / speed)
            
            if len(result) > 1: 
                if result[-2] < result[-1]:
                    fleets += 1
                else:
                    result[-1] = result[-2]
 
            #print(result, fleets)


        return fleets
        #order = reversed(timeOfArrival)
