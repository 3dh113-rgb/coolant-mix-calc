# coolant-mix-calc

切削液体积混合计算：由目标浓度与终体积求原液/水量，或由体积反算浓度。

Volumetric coolant mix math: concentrate and water from target %, or % from volumes.

## Features / 功能

- `target`：目标浓度 (%) + 终体积 → 原液与水
- `from-volumes`：原液体积 + 水体积 → 浓度 (%)

## Formulas / 公式

```
concentrate = final_volume × (percent / 100)
water       = final_volume − concentrate
percent     = concentrate / (concentrate + water) × 100
```

**仅体积比算术，无品牌推荐，也不替代折射仪实测。**  
**Volumetric mix math only. No brand recommendations; not a substitute for refractometer checks.**

## Requirements / 依赖

Python 3.9+ (stdlib only).

## Usage / 用法

```bash
python3 coolant_mix_calc.py target --percent 5 --final-volume 20
python3 coolant_mix_calc.py from-volumes --concentrate 1 --water 19
```

体积单位自洽即可（升、加仑等）。

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu
