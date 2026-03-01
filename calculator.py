"""Programmer Calculator - supports hex, binary, octal, and decimal operations."""


def parse_number(value):
    """
    Parse a number from string in various formats.
    
    Supports:
    - Hex: 0x prefix (e.g., 0xFF, 0x10)
    - Binary: 0b prefix (e.g., 0b1010, 0b11111111)
    - Octal: 0o prefix (e.g., 0o17, 0o377)
    - Decimal: no prefix (e.g., 42, 255)
    
    Args:
        value: String or int representing a number
        
    Returns:
        int: Parsed integer value
        
    Raises:
        ValueError: If the input cannot be parsed
    """
    if isinstance(value, int):
        return value
    
    if not isinstance(value, str):
        raise ValueError(f"Expected string or int, got {type(value)}")
    
    value = value.strip()
    
    try:
        # Python's int() handles 0x, 0b, 0o prefixes with base=0
        return int(value, 0)
    except ValueError:
        raise ValueError(f"Cannot parse '{value}' as a number")


def add(a, b):
    """Add two numbers."""
    return parse_number(a) + parse_number(b)


def sub(a, b):
    """Subtract b from a."""
    return parse_number(a) - parse_number(b)


def bitwise_and(a, b):
    """Bitwise AND operation."""
    return parse_number(a) & parse_number(b)


def bitwise_or(a, b):
    """Bitwise OR operation."""
    return parse_number(a) | parse_number(b)


def bitwise_xor(a, b):
    """Bitwise XOR operation."""
    return parse_number(a) ^ parse_number(b)


def bitwise_not(a):
    """
    Bitwise NOT operation.
    
    Returns the one's complement. For unsigned representation,
    mask with appropriate bit width if needed.
    """
    return ~parse_number(a)


def shl(a, bits):
    """
    Shift left operation.
    
    Args:
        a: Number to shift
        bits: Number of positions to shift left
    """
    return parse_number(a) << parse_number(bits)


def shr(a, bits):
    """
    Shift right operation (logical shift for positive numbers).
    
    Args:
        a: Number to shift
        bits: Number of positions to shift right
    """
    return parse_number(a) >> parse_number(bits)


# Convenience dictionary for operation lookup
OPERATIONS = {
    'add': add,
    'sub': sub,
    'and': bitwise_and,
    'or': bitwise_or,
    'xor': bitwise_xor,
    'not': bitwise_not,
    'shl': shl,
    'shr': shr,
}


def format_result(value, base='dec'):
    """
    Format an integer result in different bases.
    
    Args:
        value: Integer value to format
        base: Output format - 'hex', 'bin', 'oct', or 'dec'
        
    Returns:
        str: Formatted number string
    """
    if base == 'hex':
        return hex(value)
    elif base == 'bin':
        return bin(value)
    elif base == 'oct':
        return oct(value)
    else:
        return str(value)


if __name__ == '__main__':
    # Example usage
    print("Programmer Calculator")
    print("=" * 40)
    
    # Decimal operations
    print(f"add(10, 20) = {add(10, 20)}")
    print(f"sub(100, 42) = {sub(100, 42)}")
    
    # Hex operations
    print(f"add(0xFF, 0x01) = {format_result(add('0xFF', '0x01'), 'hex')}")
    print(f"and(0xFF, 0x0F) = {format_result(bitwise_and('0xFF', '0x0F'), 'hex')}")
    
    # Binary operations
    print(f"or(0b1010, 0b0101) = {format_result(bitwise_or('0b1010', '0b0101'), 'bin')}")
    print(f"xor(0b1100, 0b1010) = {format_result(bitwise_xor('0b1100', '0b1010'), 'bin')}")
    
    # Shift operations
    print(f"shl(1, 4) = {shl(1, 4)}")
    print(f"shr(16, 2) = {shr(16, 2)}")
    
    # NOT operation
    print(f"not(0b1010) = {format_result(bitwise_not('0b1010'), 'bin')}")
