if error_mask is not None:
                bg_r = "#fecaca" if error_mask[b_idx] else "#bbf7d0"
            elif b_idx <= active_idx:
                bg_r = "#dcfce7"
            else:
                bg_r = "#ffffff"

            self.create_rectangle(x1, yr, x2, yr + ch, fill=bg_r, outline=bd_c, width=bw)
            self.create_text(x1 + cw // 2, ya + ch // 2, text=str(bits_a[b_idx]), font=("Consolas", fsz, "bold"))
            self.create_text(x1 + cw // 2, yb + ch // 2, text=str(bits_b[b_idx]), font=("Consolas", fsz, "bold"))

            if b_idx <= active_idx or error_mask is not None:
                self.create_text(x1 + cw // 2, yr + ch // 2, text=str(bits_res[b_idx]), font=("Consolas", fsz, "bold"))

            if op in ("+", "-") and carries[b_idx] == 1 and b_idx <= active_idx and b_idx < bit_width - 1:
                m_cur = x1 + cw // 2
                n_pos = pos - 1
                m_next = sx + n_pos * (cw + gap) + (n_pos // 4) * nib_gap + cw // 2
                self.create_line(m_cur, sy - 24, m_cur, sy - 38, m_next, sy - 38, m_next, sy - 24, fill="#dc2626", width=2, dash=(4, 2), arrow=tk.LAST)
                if bit_width <= 16:
                    self.create_text((m_cur + m_next) // 2, sy - 47, text="+1", font=("Consolas", 8, "bold"), fill="#dc2626")