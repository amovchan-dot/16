elif op == "/":
            if b == 0:
                raise ZeroDivisionError("Ділення на нуль заборонено!")
            quot = int(a / b)
            rem = a - quot * b
            low, high = BinaryArithmeticEngine.get_bounds(bit_width, is_signed)
            overflow = not (low <= quot <= high)
            masked = quot & ((1 << bit_width) - 1)
            res_bits = [(masked >> i) & 1 for i in range(bit_width)]
            shift_protocol.append(f"Частка (10) = {quot}, Остача (10) = {rem}")
            for i in range(bit_width):
                steps.append(
                    BitStep(
                        index=i,
                        bit_a=bits_a[i],
                        bit_b=bits_b[i],
                        carry_in=0,
                        res_bit=res_bits[i],
                        carry_out=0,
                        description=f"Формування розряду частки Q[{i}] = {res_bits[i]} (остача = {rem})",
                    )
                )