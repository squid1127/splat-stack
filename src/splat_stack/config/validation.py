"""Custom validation error formatting for Splat Stack."""

from pydantic import ValidationError
from typing import Any, Type, Optional
from pydantic import BaseModel


def format_validation_error(error: ValidationError, config_source: str = "configuration", model: Optional[Type[BaseModel]] = None) -> str:
    """
    Format a Pydantic ValidationError with detailed explanations including field descriptions.
    
    Args:
        error: The ValidationError to format
        config_source: A description of where the error came from (e.g., "network.yaml")
        model: Optional Pydantic model class to extract field info from
    
    Returns:
        A formatted error message string
    """
    error_lines = [
        f"\n{'=' * 80}",
        f"❌ Validation Error in {config_source}",
        f"{'=' * 80}\n",
    ]
    
    errors = error.errors()
    error_lines.append(f"Found {len(errors)} validation error{'s' if len(errors) != 1 else ''}:\n")
    
    # Try to get the model from the error title if not provided
    if model is None:
        model = _get_model_from_error(error)
    
    for idx, err in enumerate(errors, 1):
        # Get the field path
        field_path = " → ".join(str(loc) for loc in err["loc"])
        error_type = err["type"]
        error_msg = err["msg"]
        
        # Get field info from the model if available
        field_info = _get_field_info(model, err["loc"]) if model else {}
        
        error_lines.append(f"{idx}. Field: {field_path}")
        error_lines.append(f"   Error: {error_msg}")
        
        if field_info:
            if field_info.get("description"):
                error_lines.append(f"   Explaination: {field_info['description']}")
            
            if field_info.get("examples"):
                examples = field_info["examples"]
                if isinstance(examples, list):
                    error_lines.append(f"   Examples: {', '.join(repr(ex) for ex in examples[:3])}")
                else:
                    error_lines.append(f"   Example: {repr(examples)}")
            
            if field_info.get("type_info"):
                error_lines.append(f"   Type: {field_info['type_info']}")
        
        # Add context if available
        if "ctx" in err and err["ctx"]:
            ctx = err["ctx"]
            for key, value in ctx.items():
                error_lines.append(f"   Context ({key}): {value}")
        
        # Add input value if available and not too large
        if "input" in err:
            input_val = err["input"]
            if input_val is not None:
                input_str = repr(input_val)
                if len(input_str) > 100:
                    input_str = input_str[:97] + "..."
                error_lines.append(f"   Received: {input_str}")
        
        error_lines.append("")  # Empty line between errors
    
    error_lines.extend([
        f"{'=' * 80}",
        "💡 Tip: Check your configuration file for typos or missing required fields.",
        f"{'=' * 80}\n",
    ])
    
    return "\n".join(error_lines)


def _get_model_from_error(error: ValidationError) -> Optional[Type[BaseModel]]:
    """
    Try to extract the model class from a ValidationError.
    
    Args:
        error: The ValidationError
    
    Returns:
        The model class if found, None otherwise
    """
    try:
        # In Pydantic v2, we can try to get it from the title
        if hasattr(error, 'title'):
            title = error.title
            # Title is usually "ValidationError for ModelName"
            # We'll try to import it, but this is best-effort
            # For now, just return None and rely on the caller passing it
        return None
    except Exception:
        return None


def _get_field_info(model: Optional[Type[BaseModel]], location: tuple) -> dict[str, Any]:
    """
    Extract field information from a Pydantic model.
    
    Args:
        model: The Pydantic model class (can be None)
        location: Tuple representing the field location path
    
    Returns:
        Dictionary with field information (description, examples, type)
    """
    info = {}
    
    if model is None or not hasattr(model, "model_fields"):
        return info
    
    try:
        # Navigate through nested models
        current_model = model
        field_name = None
        
        for loc in location:
            if isinstance(loc, str) and hasattr(current_model, "model_fields"):
                field_name = loc
                field = current_model.model_fields.get(loc)
                
                if field:
                    # Get description
                    if hasattr(field, "description") and field.description:
                        info["description"] = field.description
                    
                    # Get examples
                    if hasattr(field, "examples") and field.examples:
                        info["examples"] = field.examples
                    
                    # Get type information
                    if hasattr(field, "annotation"):
                        type_str = _format_type(field.annotation)
                        if type_str:
                            info["type_info"] = type_str
                    
                    # Try to navigate to nested model
                    if hasattr(field.annotation, "model_fields"):
                        current_model = field.annotation
            elif isinstance(loc, int):
                # List index - keep current model
                pass
    except Exception:
        # If we can't extract info, just return what we have
        pass
    
    return info


def _format_type(type_annotation: Any) -> str:
    """Format a type annotation into a readable string."""
    try:
        # Handle Union types (including Optional)
        if hasattr(type_annotation, "__origin__"):
            origin = type_annotation.__origin__
            
            # Handle Union types
            if origin is type(None) or str(origin) == "typing.Union":
                args = type_annotation.__args__
                type_strs = [_format_type(arg) for arg in args]
                return " | ".join(t for t in type_strs if t != "None")
            
            # Handle list, dict, etc.
            if hasattr(origin, "__name__"):
                args = getattr(type_annotation, "__args__", [])
                if args:
                    arg_strs = [_format_type(arg) for arg in args]
                    return f"{origin.__name__}[{', '.join(arg_strs)}]"
                return origin.__name__
        
        # Handle regular types
        if hasattr(type_annotation, "__name__"):
            return type_annotation.__name__
        
        return str(type_annotation)
    except Exception:
        return str(type_annotation)
