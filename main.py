class QueueSimulator:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            return None

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            return None

class Customer:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

class Bank:
    def __init__(self):
        self.queue = QueueSimulator()

    def add_customer(self, customer):
        self.queue.enqueue(customer)

    def serve_customer(self):
        customer = self.queue.dequeue()
        if customer is not None:
            print(f"Serving customer: {customer.get_name()}")
        else:
            print("No customers to serve")

    def get_queue_size(self):
        return self.queue.size()

    def get_next_customer(self):
        customer = self.queue.peek()
        if customer is not None:
            return customer.get_name()
        else:
            return None

bank = Bank()

customer1 = Customer("John")
customer2 = Customer("Alice")
customer3 = Customer("Bob")

bank.add_customer(customer1)
bank.add_customer(customer2)
bank.add_customer(customer3)

print(f"Queue size: {bank.get_queue_size()}")
print(f"Next customer: {bank.get_next_customer()}")

bank.serve_customer()
bank.serve_customer()
bank.serve_customer()

print(f"Queue size: {bank.get_queue_size()}")
print(f"Next customer: {bank.get_next_customer()}")


class QueueSimulatorRealtime(QueueSimulator):
    def __init__(self):
        super().__init__()
        self.realtime_queue = []

    def enqueue_realtime(self, item):
        self.realtime_queue.append(item)

    def dequeue_realtime(self):
        if not self.is_empty_realtime():
            return self.realtime_queue.pop(0)
        else:
            return None

    def is_empty_realtime(self):
        return len(self.realtime_queue) == 0

    def size_realtime(self):
        return len(self.realtime_queue)

    def peek_realtime(self):
        if not self.is_empty_realtime():
            return self.realtime_queue[0]
        else:
            return None

class CustomerRealtime:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

class BankRealtime:
    def __init__(self):
        self.realtime_queue = QueueSimulatorRealtime()

    def add_customer_realtime(self, customer):
        self.realtime_queue.enqueue_realtime(customer)

    def serve_customer_realtime(self):
        customer = self.realtime_queue.dequeue_realtime()
        if customer is not None:
            print(f"Serving customer: {customer.get_name()}")
        else:
            print("No customers to serve")

    def get_queue_size_realtime(self):
        return self.realtime_queue.size_realtime()

    def get_next_customer_realtime(self):
        customer = self.realtime_queue.peek_realtime()
        if customer is not None:
            return customer.get_name()
        else:
            return None

bank_realtime = BankRealtime()

customer_realtime1 = CustomerRealtime("John")
customer_realtime2 = CustomerRealtime("Alice")
customer_realtime3 = CustomerRealtime("Bob")

bank_realtime.add_customer_realtime(customer_realtime1)
bank_realtime.add_customer_realtime(customer_realtime2)
bank_realtime.add_customer_realtime(customer_realtime3)

print(f"Realtime Queue size: {bank_realtime.get_queue_size_realtime()}")
print(f"Realtime Next customer: {bank_realtime.get_next_customer_realtime()}")

bank_realtime.serve_customer_realtime()
bank_realtime.serve_customer_realtime()
bank_realtime.serve_customer_realtime()

print(f"Realtime Queue size: {bank_realtime.get_queue_size_realtime()}")
print(f"Realtime Next customer: {bank_realtime.get_next_customer_realtime()}")

class QueueSimulatorMultiThreaded(QueueSimulator):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def enqueue_multithreaded(self, item):
        with self.lock:
            self.enqueue(item)

    def dequeue_multithreaded(self):
        with self.lock:
            return self.dequeue()

    def is_empty_multithreaded(self):
        with self.lock:
            return self.is_empty()

    def size_multithreaded(self):
        with self.lock:
            return self.size()

    def peek_multithreaded(self):
        with self.lock:
            return self.peek()

import threading

class CustomerMultiThreaded:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

class BankMultiThreaded:
    def __init__(self):
        self.queue = QueueSimulatorMultiThreaded()

    def add_customer_multithreaded(self, customer):
        self.queue.enqueue_multithreaded(customer)

    def serve_customer_multithreaded(self):
        customer = self.queue.dequeue_multithreaded()
        if customer is not None:
            print(f"Serving customer: {customer.get_name()}")
        else:
            print("No customers to serve")

    def get_queue_size_multithreaded(self):
        return self.queue.size_multithreaded()

    def get_next_customer_multithreaded(self):
        customer = self.queue.peek_multithreaded()
        if customer is not None:
            return customer.get_name()
        else:
            return None

bank_multithreaded = BankMultiThreaded()

def add_customer_multithreaded(customer):
    bank_multithreaded.add_customer_multithreaded(customer)

def serve_customer_multithreaded():
    bank_multithreaded.serve_customer_multithreaded()

customer_multithreaded1 = CustomerMultiThreaded("John")
customer_multithreaded2 = CustomerMultiThreaded("Alice")
customer_multithreaded3 = CustomerMultiThreaded("Bob")

thread1 = threading.Thread(target=add_customer_multithreaded, args=(customer_multithreaded1,))
thread2 = threading.Thread(target=add_customer_multithreaded, args=(customer_multithreaded2,))
thread3 = threading.Thread(target=add_customer_multithreaded, args=(customer_multithreaded3,))

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print(f"Multithreaded Queue size: {bank_multithreaded.get_queue_size_multithreaded()}")
print(f"Multithreaded Next customer: {bank_multithreaded.get_next_customer_multithreaded()}")

thread4 = threading.Thread(target=serve_customer_multithreaded)
thread5 = threading.Thread(target=serve_customer_multithreaded)
thread6 = threading.Thread(target=serve_customer_multithreaded)

thread4.start()
thread5.start()
thread6.start()

thread4.join()
thread5.join()
thread6.join()

print(f"Multithreaded Queue size: {bank_multithreaded.get_queue_size_multithreaded()}")
print(f"Multithreaded Next customer: {bank_multithreaded.get_next_customer_multithreaded()}")


def main():
    bank = Bank()
    customer1 = Customer("John")
    customer2 = Customer("Alice")
    customer3 = Customer("Bob")
    bank.add_customer(customer1)
    bank.add_customer(customer2)
    bank.add_customer(customer3)
    print(f"Queue size: {bank.get_queue_size()}")
    print(f"Next customer: {bank.get_next_customer()}")
    bank.serve_customer()
    bank.serve_customer()
    bank.serve_customer()
    print(f"Queue size: {bank.get_queue_size()}")
    print(f"Next customer: {bank.get_next_customer()}")


if __name__ == "__main__":
    main()