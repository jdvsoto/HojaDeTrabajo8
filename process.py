class Process:
    def __init__(self, pid, vruntime):
        self.pid = pid
        self.vruntime = vruntime

    def __repr__(self):
        return f"Process(pid={self.pid}, vruntime={self.vruntime:.2f})"
