from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from schema import AgentState
from logger import logger

class Node:
    @staticmethod
    def percentage(state: AgentState):
        try:
            value = Decimal(str(state.get('value', '0')))
            percentage = Decimal(str(state.get('percentage', '0')))

            interest = (value * percentage / Decimal('100')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            logger.log_step("PercentageAgent", {"value": value, "percentage": percentage}, interest, "success")
            
            return {"operand_b": interest, "agent": "PercentageAgent", "status": "success"}
        except (InvalidOperation, ValueError, TypeError) as e:
            logger.log_step("PercentageAgent", "INVALID INPUT", str(e), "error")
            return {"status": "error"}
        
    @staticmethod
    def arithmetic(state: AgentState):
        try:
            val_a = Decimal(str(state['value']))
            val_b = Decimal(str(state['operand_b']))
            operation = state.get('operation', "add")

            if operation == "add" or operation == "+":
                result = val_a + val_b
            else:
                result = val_a + val_b

            res_final = result.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            logger.log_step("ArithmeticAgent", {"balance": val_a, "interest": val_b}, res_final, "success")
            
            return {"value": res_final, "agent": "ArithmeticAgent", "status": "success"}
        except Exception as e:
            logger.log_step("ArithmeticAgent", "ERROR", str(e), "error")
            return {"status": "error"}

    @staticmethod
    def audit(state: AgentState):
        try:
            if state.get('value') is None:
                return {"agent": "AuditAgent", "status": "failed", "audit_passed": False}

            value = Decimal(str(state['value']))
            audit_passed = value >= Decimal('0')
            current_year = state.get('current_year', 1)
            logger.log_step("AuditAgent", {"Year": current_year, "Value": value}, "PASSED", "success")
            
            return {
                "value": value, 
                "agent": "AuditAgent", 
                "status": "success", 
                "audit_passed": audit_passed,
                "current_year": current_year + 1
            }
        except Exception as e:
            logger.log_step("AuditAgent", "AUDIT_ERROR", str(e), "error")
            return {"value": None, "agent": "AuditAgent", "status": "error", "audit_passed": False}