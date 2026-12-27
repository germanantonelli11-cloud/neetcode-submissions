class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = len(position)
        cars = sorted(zip(position, speed))
        #print(cars)
        hours = []

        for pos, spd in cars:
            hours.append((target - pos) / spd)
            #print(hours)
        #hours = sorted(hours, reverse = True)
            
            #print(hours,fleets)
        
            while len(hours) > 1 and hours[-2] <= hours[-1]:
                fleets -= 1
                hours[-2] = hours[-1]
                hours.pop()
                
            #print(fleets)

        
        return fleets