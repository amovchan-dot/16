@staticmethod
    def get_all_codes(value: int, bit_width: int) -> Dict[str, str]:
        low, high = BinaryArithmeticEngine.get_bounds(bit_width, True)
        if not (low <= value <= high):
            raise ValueError(f"Для знакового подання ({bit_width} біт) число має бути в межах [{low}; {high}].")

        sign_bit = "1" if value < 0 else "0"
        mag_bits = format(abs(value) & ((1 << (bit_width - 1)) - 1), f"0{bit_width - 1}b")
        direct = sign_bit + mag_bits

        if value >= 0:
            ones = direct
            twos = direct
        else:
            ones = "1" + "".join("1" if c == "0" else "0" for c in mag_bits)
            twos_bits = BinaryArithmeticEngine.int_to_bits(value, bit_width, True)
            twos = BinaryArithmeticEngine.bits_to_str(twos_bits, False)

        return {"direct": direct, "ones": ones, "twos": twos}