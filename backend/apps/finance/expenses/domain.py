from apps.platform.core.state import State, StateMachine, machine


@machine
class ExpenseStatus(StateMachine):
    key = "expense"
    states = (State("WAITING_APPROVAL", "Waiting approval", "warn"), State("APPROVED", "Approved", "good"),
              State("VOIDED", "Voided", "neutral"))
    transitions = {"WAITING_APPROVAL": ("APPROVED", "VOIDED"), "APPROVED": ("VOIDED",)}
