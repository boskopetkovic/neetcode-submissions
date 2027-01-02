class Twitter:

    def __init__(self):
        self.posts = list() # (tweetId, userId)
        self.following = collections.defaultdict(set)
        self.idx = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush_max(self.posts, (self.idx,tweetId, userId))
        self.idx += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        followed = self.following[userId]
        feed = list()
        for post in self.posts:
            _, tweetId, posterId = post
            if posterId == userId or posterId in followed:
                heapq.heappush_max(feed,post) 
        res = []
        i, n = 0, len(feed)
        while i < n and len(res) != 10:
            _, tweetId, tweeterId = heapq.heappop_max(feed)
            if tweeterId == userId or tweeterId in followed:
                res.append(tweetId)
            i += 1
        return res 
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.following[followerId] or followerId == followeeId:
            return
        self.following[followerId].remove(followeeId)
