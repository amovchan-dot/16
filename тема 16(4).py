if op in ("+", "-"):
            cin = 0
            for i in range(bit_width):
                ba, bb = bits_a[i], bits_b[i]
                s = ba ^ bb ^ cin
                cout = (ba & bb) | (cin & (ba ^ bb))
                res_bits[i] = s
                carries[i] = cout
                steps.append(
                    BitStep(
                        index=i,
                        bit_a=ba,
                        bit_b=bb,
                        carry_in=cin,
                        res_bit=s,
                        carry_out=cout,
                        description=f"Розряд b{i}: {ba} + {bb} + Cin({cin}) = {s}, перенос Cout = {cout}",
                    )
                )
                cin = cout

            if is_signed:
                c_in_sign = carries[bit_width - 2] if bit_width >= 2 else 0
                c_out_sign = carries[bit_width - 1]
                overflow = c_in_sign != c_out_sign
            else:
                overflow = carries[bit_width - 1] == 1