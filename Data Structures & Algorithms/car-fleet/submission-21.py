class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        timeOfArrival = 0
        fleets = 0#len(position)
        result = []
        cars = sorted(zip(position, speed))
        for pos, spd in reversed(cars):
            result.append((target - pos) / spd)       
            #print(result, fleets)
            if timeOfArrival < result[-1]:
                fleets += 1
                timeOfArrival = result[-1] 
            #print(result, fleets, timeOfArrival)
        #fleets = len(position) - fleets
        return fleets 