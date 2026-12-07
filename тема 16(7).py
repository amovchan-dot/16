is_ok = ans == ex["expected"]
        elapsed = max(1, int(time.time() - self.exercise_start_ts))

        user_bits = [int(c) for c in reversed(ans)]
        exp_bits = [int(c) for c in reversed(ex["expected"])]
        err_mask = [user_bits[i] != exp_bits[i] for i in range(w)]

        self.tr_canvas.draw_grid(
            ex["sim"]["bits_a"], ex["sim"]["bits_b"], user_bits, ex["sim"]["carries"],
            w, w - 1, ex["signed"], ex["sim"]["overflow"], ex["op"], error_mask=err_mask
        )

        err_cat = None
        if not is_ok:
            if err_mask[w - 1] and ex["signed"]:
                err_cat = "Помилка у знаковому розряді / доповняльному коді"
            elif ex["op"] in ("+", "-"):
                err_cat = "Помилка міжрозрядного переносу (Carry)"
            else:
                err_cat = f"Помилка при виконанні операції '{ex['op']}'"

        self.db.log_attempt(
            actor_id, actor_name, actor_grp, "Тренажер",
            f"{ex['a']} {ex['op']} {ex['b']} ({w} біт)", ans, ex["expected"], is_ok, err_cat, elapsed
        )