from typing import List, Dict, Optional
from .schema import COREPOutput

class Validator:
    def __init__(self):
        pass

    def _is_out_of_scope(self, data: COREPOutput) -> bool:
        """Detects if a response is out-of-scope (not a valid COREP mapping)."""
        return data.template == "Not applicable"

    def validate_response(self, data: COREPOutput) -> List[str]:
        """Applies additional validation rules to the COREP data and returns flags."""
        flags = []
        
        # Skip validation for out-of-scope questions
        if self._is_out_of_scope(data):
            return flags
        
        # Check for missing values (only for valid COREP mappings)
        if data.value is None or data.value == "":
            flags.append(f"Warning: Missing value for {data.template} - {data.row}")
        
        # Check for negative values in specific fields (basic implementation)
        try:
            if isinstance(data.value, (int, float)) and data.value < 0:
                flags.append(f"Warning: Negative value detected for {data.template} - {data.row}")
            elif isinstance(data.value, str):
                # Clean string like '1,500,000'
                val_str = data.value.replace(',', '').replace(' ', '')
                if val_str:
                    val = float(val_str)
                    if val < 0:
                        flags.append(f"Warning: Negative value detected for {data.template} - {data.row}")
        except ValueError:
            pass
                
        return flags
