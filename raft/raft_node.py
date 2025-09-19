from pysyncobj import SyncObj, SyncObjConf, replicated

class RaftNode(SyncObj):
    def __init__(self, selfAddr, partnerAddrs):
        super(RaftNode, self).__init__(selfAddr, partnerAddrs)

    @replicated
    def append_log(self, entry):
        print(f"Log appended: {entry}")