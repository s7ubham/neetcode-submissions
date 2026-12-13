class TimeMap:
    # {
    #     timeSeries:
    #         {
    #             alice:
    #                 {
    #                     1:"happy,sad,etc",
    #                     2:"happy,sad,etc"
    #                 }
    #         },
    #         {
    #             james:
    #                 {
    #                     1:"happy,sad,etc",
    #                     2:"happy,sad,etc"
    #                 }
    #         }
    # }

    def __init__(self):
        self.timeSeries = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key in self.timeSeries:
            self.timeSeries[key][timestamp]=value
        else:
            self.timeSeries[key] = {timestamp:value}

        

    def get(self, key: str, timestamp: int) -> str:
        
        #binary search
        listOfKeys=[]
        if key in self.timeSeries:
            listOfKeys = list(self.timeSeries[key].keys())
        l=0
        r= len(listOfKeys)-1
        res=""
        while l<=r:
            m = (l + r) // 2
            if timestamp >= listOfKeys[m]:
                res = self.timeSeries[key][listOfKeys[m]]
                l=m+1
            else:
                r=m-1
        return res


        
        
