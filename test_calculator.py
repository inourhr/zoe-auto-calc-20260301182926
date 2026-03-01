"""Unit tests for programmer calculator."""

import unittest
from calculator import (
    parse_number, add, sub, bitwise_and, bitwise_or, 
    bitwise_xor, bitwise_not, shl, shr, format_result
)


class TestParseNumber(unittest.TestCase):
    """Test number parsing in different bases."""
    
    def test_parse_decimal(self):
        """Test decimal number parsing."""
        self.assertEqual(parse_number("42"), 42)
        self.assertEqual(parse_number("255"), 255)
        self.assertEqual(parse_number("0"), 0)
        
    def test_parse_hex(self):
        """Test hexadecimal number parsing."""
        self.assertEqual(parse_number("0xFF"), 255)
        self.assertEqual(parse_number("0x10"), 16)
        self.assertEqual(parse_number("0xA"), 10)
        self.assertEqual(parse_number("0x0"), 0)
        
    def test_parse_binary(self):
        """Test binary number parsing."""
        self.assertEqual(parse_number("0b1010"), 10)
        self.assertEqual(parse_number("0b11111111"), 255)
        self.assertEqual(parse_number("0b0"), 0)
        self.assertEqual(parse_number("0b1"), 1)
        
    def test_parse_octal(self):
        """Test octal number parsing."""
        self.assertEqual(parse_number("0o17"), 15)
        self.assertEqual(parse_number("0o377"), 255)
        self.assertEqual(parse_number("0o10"), 8)
        self.assertEqual(parse_number("0o0"), 0)
        
    def test_parse_int_passthrough(self):
        """Test that integers are passed through."""
        self.assertEqual(parse_number(42), 42)
        self.assertEqual(parse_number(0), 0)
        
    def test_parse_invalid(self):
        """Test invalid input handling."""
        with self.assertRaises(ValueError):
            parse_number("invalid")
        with self.assertRaises(ValueError):
            parse_number("0xZZ")


class TestAddition(unittest.TestCase):
    """Test addition operations."""
    
    def test_add_decimal(self):
        """Test decimal addition."""
        self.assertEqual(add(10, 20), 30)
        self.assertEqual(add(100, 42), 142)
        
    def test_add_hex(self):
        """Test hexadecimal addition."""
        self.assertEqual(add("0xFF", "0x01"), 256)
        self.assertEqual(add("0x10", "0x10"), 32)
        
    def test_add_binary(self):
        """Test binary addition."""
        self.assertEqual(add("0b1010", "0b0101"), 15)
        self.assertEqual(add("0b1111", "0b0001"), 16)
        
    def test_add_mixed(self):
        """Test addition with mixed bases."""
        self.assertEqual(add("0xFF", 1), 256)
        self.assertEqual(add("0b1010", "0xA"), 20)


class TestSubtraction(unittest.TestCase):
    """Test subtraction operations."""
    
    def test_sub_decimal(self):
        """Test decimal subtraction."""
        self.assertEqual(sub(100, 42), 58)
        self.assertEqual(sub(50, 25), 25)
        
    def test_sub_hex(self):
        """Test hexadecimal subtraction."""
        self.assertEqual(sub("0xFF", "0x0F"), 240)
        self.assertEqual(sub("0x20", "0x10"), 16)
        
    def test_sub_binary(self):
        """Test binary subtraction."""
        self.assertEqual(sub("0b1111", "0b0101"), 10)
        self.assertEqual(sub("0b1010", "0b0010"), 8)


class TestBitwiseAnd(unittest.TestCase):
    """Test bitwise AND operations."""
    
    def test_and_decimal(self):
        """Test decimal AND."""
        self.assertEqual(bitwise_and(12, 10), 8)  # 0b1100 & 0b1010 = 0b1000
        self.assertEqual(bitwise_and(15, 7), 7)   # 0b1111 & 0b0111 = 0b0111
        
    def test_and_hex(self):
        """Test hexadecimal AND."""
        self.assertEqual(bitwise_and("0xFF", "0x0F"), 15)
        self.assertEqual(bitwise_and("0xF0", "0x0F"), 0)
        
    def test_and_binary(self):
        """Test binary AND."""
        self.assertEqual(bitwise_and("0b1100", "0b1010"), 8)
        self.assertEqual(bitwise_and("0b1111", "0b0000"), 0)


class TestBitwiseOr(unittest.TestCase):
    """Test bitwise OR operations."""
    
    def test_or_decimal(self):
        """Test decimal OR."""
        self.assertEqual(bitwise_or(12, 10), 14)  # 0b1100 | 0b1010 = 0b1110
        self.assertEqual(bitwise_or(8, 7), 15)    # 0b1000 | 0b0111 = 0b1111
        
    def test_or_hex(self):
        """Test hexadecimal OR."""
        self.assertEqual(bitwise_or("0xF0", "0x0F"), 255)
        self.assertEqual(bitwise_or("0x00", "0xFF"), 255)
        
    def test_or_binary(self):
        """Test binary OR."""
        self.assertEqual(bitwise_or("0b1010", "0b0101"), 15)
        self.assertEqual(bitwise_or("0b1100", "0b0011"), 15)


class TestBitwiseXor(unittest.TestCase):
    """Test bitwise XOR operations."""
    
    def test_xor_decimal(self):
        """Test decimal XOR."""
        self.assertEqual(bitwise_xor(12, 10), 6)  # 0b1100 ^ 0b1010 = 0b0110
        self.assertEqual(bitwise_xor(15, 15), 0)  # Same values = 0
        
    def test_xor_hex(self):
        """Test hexadecimal XOR."""
        self.assertEqual(bitwise_xor("0xFF", "0x0F"), 240)
        self.assertEqual(bitwise_xor("0xAA", "0xAA"), 0)
        
    def test_xor_binary(self):
        """Test binary XOR."""
        self.assertEqual(bitwise_xor("0b1100", "0b1010"), 6)
        self.assertEqual(bitwise_xor("0b1111", "0b0000"), 15)


class TestBitwiseNot(unittest.TestCase):
    """Test bitwise NOT operations."""
    
    def test_not_decimal(self):
        """Test decimal NOT."""
        self.assertEqual(bitwise_not(0), -1)
        self.assertEqual(bitwise_not(1), -2)
        self.assertEqual(bitwise_not(-1), 0)
        
    def test_not_hex(self):
        """Test hexadecimal NOT."""
        # NOT inverts all bits, so positive becomes negative
        self.assertEqual(bitwise_not("0x00"), -1)
        self.assertEqual(bitwise_not("0xFF"), -256)
        
    def test_not_binary(self):
        """Test binary NOT."""
        self.assertEqual(bitwise_not("0b0000"), -1)
        self.assertEqual(bitwise_not("0b1010"), -11)


class TestShiftLeft(unittest.TestCase):
    """Test left shift operations."""
    
    def test_shl_decimal(self):
        """Test decimal shift left."""
        self.assertEqual(shl(1, 4), 16)   # 1 << 4 = 16
        self.assertEqual(shl(5, 2), 20)   # 5 << 2 = 20
        self.assertEqual(shl(1, 0), 1)    # No shift
        
    def test_shl_hex(self):
        """Test hexadecimal shift left."""
        self.assertEqual(shl("0x01", 8), 256)
        self.assertEqual(shl("0x0F", 4), 240)
        
    def test_shl_binary(self):
        """Test binary shift left."""
        self.assertEqual(shl("0b0001", 3), 8)
        self.assertEqual(shl("0b1010", 1), 20)


class TestShiftRight(unittest.TestCase):
    """Test right shift operations."""
    
    def test_shr_decimal(self):
        """Test decimal shift right."""
        self.assertEqual(shr(16, 2), 4)   # 16 >> 2 = 4
        self.assertEqual(shr(255, 4), 15) # 255 >> 4 = 15
        self.assertEqual(shr(1, 0), 1)    # No shift
        
    def test_shr_hex(self):
        """Test hexadecimal shift right."""
        self.assertEqual(shr("0xFF", 4), 15)
        self.assertEqual(shr("0x100", 8), 1)
        
    def test_shr_binary(self):
        """Test binary shift right."""
        self.assertEqual(shr("0b1000", 3), 1)
        self.assertEqual(shr("0b1111", 2), 3)


class TestFormatResult(unittest.TestCase):
    """Test result formatting."""
    
    def test_format_hex(self):
        """Test hexadecimal formatting."""
        self.assertEqual(format_result(255, 'hex'), '0xff')
        self.assertEqual(format_result(16, 'hex'), '0x10')
        
    def test_format_bin(self):
        """Test binary formatting."""
        self.assertEqual(format_result(10, 'bin'), '0b1010')
        self.assertEqual(format_result(15, 'bin'), '0b1111')
        
    def test_format_oct(self):
        """Test octal formatting."""
        self.assertEqual(format_result(8, 'oct'), '0o10')
        self.assertEqual(format_result(15, 'oct'), '0o17')
        
    def test_format_dec(self):
        """Test decimal formatting."""
        self.assertEqual(format_result(42, 'dec'), '42')
        self.assertEqual(format_result(255, 'dec'), '255')


if __name__ == '__main__':
    unittest.main()
