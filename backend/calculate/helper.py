from .logger import get_logger

logger = get_logger(__name__)

class Calculator:
    @staticmethod
    def add(pint_first_number: int, pint_second_number: int) -> int:
        try:
            return pint_first_number + pint_second_number
        
        except Exception as e:
            logger.error(f"Error in add: {e}", exc_info=True)
            raise

    @staticmethod
    def subtract(pint_first_number:int,pint_second_number:int)->int:
        try:
            return pint_first_number - pint_second_number
        except Exception as e:
            logger.error(f"Error in subtract:{e}",exc_info=True)
            raise
    @staticmethod
    def multiplication(pint_first_number:int,pint_second_number:int)->int:
        try:
            return pint_first_number * pint_second_number
        except Exception as e:
            logger.error(f"Error in multiplication:{e}",exc_info=True)
            raise

    @staticmethod
    def divide(pint_first_number:int,pint_second_number:int)->int:
        try:
            if pint_second_number == 0:
                raise ValueError("Division Not Possible")
            return pint_first_number/pint_second_number
        except Exception as e:
            logger.error(f"Error in divide:{e}",exc_info=True)
            raise
            
    
        


