@staticmethod
    def convert_radix_with_steps(number_str: str, from_base: int) -> Dict[str, object]:
        clean = number_str.strip().upper()
        try:
            dec_val = int(clean, from_base)
        except ValueError:
            raise ValueError(f"Некоректний запис числа '{number_str}' для системи з основою {from_base}.")

        abs_val = abs(dec_val)
        sign_prefix = "-" if dec_val < 0 else ""

        def build_div_steps(n: int, base: int) -> List[str]:
            if n == 0:
                return [f"0 / {base} = 0 (остача 0)"]
            steps = []
            digits = "0123456789ABCDEF"
            curr = n
            while curr > 0:
                q, r = divmod(curr, base)
                steps.append(f"{curr:>6} ÷ {base:<2} = {q:<6} | остача: {digits[r]}")
                curr = q
            return steps

        return {
            "dec": dec_val,
            "bin": sign_prefix + bin(abs_val)[2:],
            "oct": sign_prefix + oct(abs_val)[2:],
            "hex": sign_prefix + hex(abs_val)[2:].upper(),
            "steps_bin": build_div_steps(abs_val, 2),
            "steps_oct": build_div_steps(abs_val, 8),
            "steps_hex": build_div_steps(abs_val, 16),
        }