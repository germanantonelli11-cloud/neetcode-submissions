class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        timeOfArrival = 0
        fleets = len(position)
        result = []
        cars = sorted(zip(position, speed))
        for pos, spd in reversed(cars):
            result.append((target - pos) / spd)       
            #print(result, fleets)
            if (len(result) > 1 and result[-2] >= result[-1]):
                fleets -= 1
                result[-1] = result[-2] 
            #print(result, fleets)
        #fleets = len(position) - fleets
        return fleets 