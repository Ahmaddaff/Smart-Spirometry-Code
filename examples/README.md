# Examples

- `serial_monitor.py` — streams live `t_ms,flow_lps,volume_l` samples from the
  ESP32 over USB serial and prints a rolling sample count.

```bash
pip install pyserial
python serial_monitor.py COM3
```
