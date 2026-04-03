from enum import Enum, auto

# 1. States & Events Definitions
class AtmState(Enum):
    IDLE = auto()
    CHECKING_PIN = auto()
    DISPENSING = auto()

class AtmEvent(Enum):
    INSERT_CARD = auto()
    ENTER_PIN = auto()
    TAKE_CASH = auto()

# FSM Class
class SimplifiedATM:
    def __init__(self):
        self.current_state = AtmState.IDLE
        print(f"System Initialized. State: {self.current_state.name}")

    # 4. Actions (Operations)
    def ask_for_pin(self):
        print("ACTION: Please enter your 4-digit PIN on the keypad.")

    def give_money(self):
        print("ACTION: Dispensing cash... Please take your money.")

    def eject_card(self):
        print("ACTION: Ejecting card... Please take your card.")

    # 5. Transition Logic
    def handle_event(self, event: AtmEvent, pin_valid: bool = None):
        print(f"\n--- Event Received: {event.name} ---")
        
        if self.current_state == AtmState.IDLE:
            if event == AtmEvent.INSERT_CARD:
                self.ask_for_pin()
                self.current_state = AtmState.CHECKING_PIN
                
        elif self.current_state == AtmState.CHECKING_PIN:
            if event == AtmEvent.ENTER_PIN:
                # 3. Guards evaluated here
                if pin_valid is True:
                    self.give_money()
                    self.current_state = AtmState.DISPENSING
                elif pin_valid is False:
                    print("ERROR: Invalid PIN.")
                    self.eject_card()
                    self.current_state = AtmState.IDLE
                    
        elif self.current_state == AtmState.DISPENSING:
            if event == AtmEvent.TAKE_CASH:
                self.eject_card()
                self.current_state = AtmState.IDLE
                
        else:
            print(f"Event {event.name} ignored in state {self.current_state.name}.")

        print(f"Current State is now: {self.current_state.name}")

atm = SimplifiedATM()
    
# Successful Transaction Sequence
atm.handle_event(AtmEvent.INSERT_CARD)
atm.handle_event(AtmEvent.ENTER_PIN, pin_valid=True)
atm.handle_event(AtmEvent.TAKE_CASH)

# Failed Transaction Sequence (Wrong PIN)
atm.handle_event(AtmEvent.INSERT_CARD)
atm.handle_event(AtmEvent.ENTER_PIN, pin_valid=False)