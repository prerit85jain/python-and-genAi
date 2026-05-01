import heapq

class TicketSystem:
    def __init__(self):
        self.queue = []

    def add_ticket(self, customer, priority):
        heapq.heappush(self.queue, (priority, customer))

    def process_ticket(self):
        if self.queue:
            priority, customer = heapq.heappop(self.queue)
            print("Processing", customer)

system = TicketSystem()
system.add_ticket("Regular", 3)
system.add_ticket("VIP", 1)
system.process_ticket()
