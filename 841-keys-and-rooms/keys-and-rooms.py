class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        v={0}
        q=[0]
        while q:
            m=q.pop(0)
            for i in rooms[m]:
                if i not in v:
                    v.add(i)
                    q.append(i)
        return len(v)==len(rooms)

        
        