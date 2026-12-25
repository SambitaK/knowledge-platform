import random
import time
from datetime import datetime

SOURCES = ["web_app", "mobile_app", "warehouse"]

MESSAGES = {
    "placed": ["Order placed successfully", "Customer confirmed the order"],
    "packed": ["Items packed and ready to ship", "Packing completed at the warehouse"],
    "shipped": ["Package handed to the courier", "Order is on its way"],
    "delayed": ["Package delayed due to heavy rain", "Courier delayed, vehicle breakdown"],
    "delivered": ["Order delivered to the customer", "Package received at the door"],
}


def make_event():
    status = random.choice(list(MESSAGES.keys()))
    return {
        "order_id": "ORD-" + str(random.randint(1000, 9999)),
        "timestamp": datetime.now().isoformat(),
        "source": random.choice(SOURCES),
        "status": status,
        "message": random.choice(MESSAGES[status]),
    }


# NEW: takes a good event and damages it on purpose
def make_dirty(event):
    dirty = event.copy()  # copy so the original stays untouched
    problem = random.choice(["missing_field", "messy_text", "bad_date"])

    if problem == "missing_field":
        # remove one field completely
        del dirty[random.choice(["source", "status", "message"])]
    elif problem == "messy_text":
        # extra spaces and wrong capitals
        dirty["status"] = "  " + dirty["status"].upper() + " "
        dirty["message"] = dirty["message"].lower() + "   "
    elif problem == "bad_date":
        # a different date format than the others
        dirty["timestamp"] = datetime.now().strftime("%d/%m/%Y %I:%M %p")

    return dirty


# # NEW: the endless loop
# last_event = None
# print("Generating events... press Ctrl+C to stop")

# try:
#     while True:
#         event = make_event()
#         chance = random.random()  # a number between 0 and 1

#         if chance < 0.15:                                  # 15% of the time: dirty
#             event = make_dirty(event)
#         elif chance < 0.25 and last_event is not None:     # 10%: duplicate
#             event = last_event

#         last_event = event
#         print(event)
#         time.sleep(random.uniform(1, 2))                   # wait 1-2 seconds
# except KeyboardInterrupt:
#     print("Stopped.")

# The endless loop, now wrapped in a function so other files can use it
def stream_events():
    last_event = None
    while True:
        event = make_event()
        chance = random.random()

        if chance < 0.15:
            event = make_dirty(event)
        elif chance < 0.25 and last_event is not None:
            event = last_event

        last_event = event
        yield event                       # hands out one event, then pauses here
        time.sleep(random.uniform(1, 2))


# This block runs only when you run THIS file directly
if __name__ == "__main__":
    print("Generating events... press Ctrl+C to stop")
    try:
        for event in stream_events():
            print(event)
    except KeyboardInterrupt:
        print("Stopped.")